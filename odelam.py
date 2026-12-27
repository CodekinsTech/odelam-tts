"""Odelam TTS by Zyot Lab: offline text-to-speech in 31 languages.

pip install onnxruntime numpy soundfile
python odelam.py "Hello, I am Odelam." --lang en --voice odelam_F1 --out hello.wav
"""
import argparse, json, os, re, unicodedata
import numpy as np
import onnxruntime as ort

LANGS = ["en", "ko", "ja", "ar", "bg", "cs", "da", "de", "el", "es", "et", "fi", "fr", "hi", "hr", "hu", "id",
         "it", "lt", "lv", "nl", "pl", "pt", "ro", "ru", "sk", "sl", "sv", "tr", "uk", "vi", "na"]

REPL = [("–", "-"), ("‑", "-"), ("—", "-"), ("_", " "), ("“", '"'), ("”", '"'), ("‘", "'"), ("’", "'"),
        ("´", "'"), ("`", "'"), ("[", " "), ("]", " "), ("|", " "), ("/", " "), ("#", " "), ("→", " "), ("←", " ")]
EMOJI = re.compile("[\U0001F600-\U0001F64F\U0001F300-\U0001F5FF\U0001F680-\U0001F6FF\U0001F700-\U0001F77F"
                   "\U0001F780-\U0001F7FF\U0001F800-\U0001F8FF\U0001F900-\U0001F9FF\U0001FA00-\U0001FA6F"
                   "\U0001FA70-\U0001FAFF☀-⛿✀-➿\U0001F1E6-\U0001F1FF]+")
END_PUNCT = re.compile(r".*[.!?;:,'\"“”‘’)\]}…。」』】〉》›»]$", re.S)


def preprocess(text, lang):
    assert lang in LANGS, lang
    t = unicodedata.normalize("NFKD", text)
    t = EMOJI.sub("", t)
    for k, v in REPL:
        t = t.replace(k, v)
    t = re.sub(r"[♥☆♡©\\]", "", t)
    t = t.replace("@", " at ").replace("e.g.,", "for example, ").replace("i.e.,", "that is, ")
    for a, b in ((" ,", ","), (" .", "."), (" !", "!"), (" ?", "?"), (" ;", ";"), (" :", ":"), (" '", "'")):
        t = t.replace(a, b)
    while '""' in t: t = t.replace('""', '"')
    while "''" in t: t = t.replace("''", "'")
    while "``" in t: t = t.replace("``", "`")
    t = re.sub(r"\s+", " ", t).strip()
    if not END_PUNCT.match(t):
        t += "."
    return f"<{lang}>{t}</{lang}>"


class Odelam:
    def __init__(self, model_dir=os.path.dirname(os.path.abspath(__file__)), threads=0, providers=("CPUExecutionProvider",)):
        o = os.path.join(model_dir, "onnx")
        so = ort.SessionOptions()
        if threads: so.intra_op_num_threads = threads
        mk = lambda n: ort.InferenceSession(os.path.join(o, n + ".onnx"), so, providers=list(providers))
        self.dp, self.te, self.voc = (mk(n) for n in ("duration_predictor", "text_encoder", "vocoder"))
        self.ve = ort.InferenceSession(os.path.join(model_dir, "odelam_vector_estimator_2_4step.onnx"), so,
                                       providers=list(providers))
        cfg = json.load(open(os.path.join(o, "tts.json"), encoding="utf-8"))
        self.sr = cfg["ae"]["sample_rate"]
        self.chunk = cfg["ae"]["base_chunk_size"] * cfg["ttl"]["chunk_compress_factor"]
        self.ldim = cfg["ttl"]["latent_dim"] * cfg["ttl"]["chunk_compress_factor"]
        self.indexer = np.array(json.load(open(os.path.join(o, "unicode_indexer.json"))), dtype=np.int64)
        self.vdir = os.path.join(model_dir, "voice_styles")
        self._styles = {}

    def style(self, name):
        if name not in self._styles:
            d = json.load(open(os.path.join(self.vdir, name + ".json")))
            g = lambda k: np.array(d[k]["data"], dtype=np.float32).reshape(d[k]["dims"])
            self._styles[name] = (g("style_ttl"), g("style_dp"))
        return self._styles[name]

    def tokens(self, text, lang):
        t = preprocess(text, lang)
        cps = np.array([ord(c) for c in t], dtype=np.int64)
        ids = self.indexer[cps & 0xFFFF][None, :]
        mask = np.ones((1, 1, ids.shape[1]), dtype=np.float32)
        return ids, mask

    def prepare(self, text, lang, voice, speed=1.0, seed=0):
        """Everything the vector estimator needs, plus the starting noise."""
        ttl, dp = self.style(voice)
        ids, tmask = self.tokens(text, lang)
        dur = self.dp.run(None, {"text_ids": ids, "style_dp": dp, "text_mask": tmask})[0].astype(np.float32) / speed
        emb = self.te.run(None, {"text_ids": ids, "style_ttl": ttl, "text_mask": tmask})[0]
        llen = int((int(dur.max() * self.sr) + self.chunk - 1) // self.chunk)
        true_len = (int(dur[0] * self.sr) + self.chunk - 1) // self.chunk
        lmask = np.zeros((1, 1, llen), dtype=np.float32); lmask[..., :true_len] = 1
        rng = np.random.default_rng(seed)
        noise = (rng.standard_normal((1, self.ldim, llen)).astype(np.float32)) * lmask
        return dict(ttl=ttl, emb=emb, tmask=tmask, lmask=lmask, noise=noise, dur=float(dur[0]))

    def denoise(self, p, steps):
        """Run the flow-matching loop (Euler step is inside the model). Returns the final latent."""
        x = p["noise"]
        tot = np.array([steps], dtype=np.float32)
        for s in range(steps):
            x = self.ve.run(None, {"noisy_latent": x, "text_emb": p["emb"], "style_ttl": p["ttl"],
                              "latent_mask": p["lmask"], "text_mask": p["tmask"],
                              "current_step": np.array([s], dtype=np.float32), "total_step": tot})[0]
        return x

    def vocode(self, latent, dur):
        wav = self.voc.run(None, {"latent": latent})[0].reshape(-1)
        return wav[: int(self.sr * dur)]

    def speak(self, text, lang="en", voice="odelam_F1", steps=4, speed=1.0, seed=0):
        """Returns (audio, sample_rate). steps: 2 = fastest, 4 = best quality."""
        p = self.prepare(text, lang, voice, speed, seed)
        audio = self.vocode(self.denoise(p, steps), p["dur"]).astype(np.float32)
        return audio * min(1.0, 0.95 / max(float(np.abs(audio).max()), 1e-6)), self.sr


if __name__ == "__main__":
    import soundfile as sf
    a = argparse.ArgumentParser()
    a.add_argument("text"); a.add_argument("--lang", default="en"); a.add_argument("--voice", default="odelam_F1")
    a.add_argument("--steps", type=int, default=4, choices=(2, 4)); a.add_argument("--out", default="odelam.wav")
    v = a.parse_args()
    audio, sr = Odelam().speak(v.text, v.lang, v.voice, v.steps)
    sf.write(v.out, audio, sr); print("saved", v.out)
