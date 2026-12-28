# Odelam TTS

**Fast, offline text-to-speech by Zyot Lab. 31 languages, 23 voices, speech in just 2 steps.**

> **Free for personal use. Free for business up to 1 lakh (100,000) customers. Above that, a paid licence is needed: [codekins.tech](https://codekins.tech).** [Full terms](ODELAM_LICENSE.md)

## [Try the live demo](https://huggingface.co/spaces/hiteshluke/odelam-tts-demo)

Type your own words and hear any of the 23 voices. It runs free in your browser, and your text stays on your device.

[![Odelam TTS: offline text-to-speech. Open the live demo and film](assets/cover.jpg)](https://huggingface.co/spaces/hiteshluke/odelam-tts-demo)

- **Runs on your device.** No cloud, no API key, no internet needed after download.
- **Fast.** Full speech in 2 or 4 steps, about 4x faster than real time on a desktop CPU (Intel i5-12600K).
- **Clear.** 0.9% word error rate in our English test, at 2 steps as well as 4.
- **23 voices.** 11 female and 12 male, each usable in every supported language.
- **Ready to ship.** Plain ONNX files, no PyTorch needed.

**[Download on Hugging Face](https://huggingface.co/hiteshluke/odelam-tts)**

## Listen

[English, F1](https://huggingface.co/hiteshluke/odelam-tts/resolve/main/samples/en_odelam_F1.mp3) · [English, F2](https://huggingface.co/hiteshluke/odelam-tts/resolve/main/samples/en_odelam_F2.mp3) · [English, F3 (Cute)](https://huggingface.co/hiteshluke/odelam-tts/resolve/main/samples/en_odelam_F3.mp3) · [Hindi, F3 (Cute)](https://huggingface.co/hiteshluke/odelam-tts/resolve/main/samples/hi_odelam_F3.mp3) · [English, F6 (Natural)](https://huggingface.co/hiteshluke/odelam-tts/resolve/main/samples/en_odelam_F6.mp3) · [Hindi, F6 (Natural)](https://huggingface.co/hiteshluke/odelam-tts/resolve/main/samples/hi_odelam_F6.mp3) · [English, F4 (Bubbly)](https://huggingface.co/hiteshluke/odelam-tts/resolve/main/samples/en_odelam_F4.mp3) · [Hindi, F4 (Bubbly)](https://huggingface.co/hiteshluke/odelam-tts/resolve/main/samples/hi_odelam_F4.mp3) · [English, F5 (Sweet)](https://huggingface.co/hiteshluke/odelam-tts/resolve/main/samples/en_odelam_F5.mp3) · [Hindi, F5 (Sweet)](https://huggingface.co/hiteshluke/odelam-tts/resolve/main/samples/hi_odelam_F5.mp3) · [English, M1](https://huggingface.co/hiteshluke/odelam-tts/resolve/main/samples/en_odelam_M1.mp3) · [English, M3](https://huggingface.co/hiteshluke/odelam-tts/resolve/main/samples/en_odelam_M3.mp3) · [Hindi, F1](https://huggingface.co/hiteshluke/odelam-tts/resolve/main/samples/hi_odelam_F1.mp3) · [Spanish, F1](https://huggingface.co/hiteshluke/odelam-tts/resolve/main/samples/es_odelam_F1.mp3) · [German, F1](https://huggingface.co/hiteshluke/odelam-tts/resolve/main/samples/de_odelam_F1.mp3) · [Japanese, F1](https://huggingface.co/hiteshluke/odelam-tts/resolve/main/samples/ja_odelam_F1.mp3)

## Quick start

```bash
pip install -U huggingface_hub onnxruntime numpy soundfile
hf download hiteshluke/odelam-tts --local-dir odelam-tts
cd odelam-tts
python odelam.py "Hello, I am Odelam." --lang en --voice odelam_F1 --out hello.wav
```

Or from Python:

```python
from odelam import Odelam
import soundfile as sf

tts = Odelam()
audio, sr = tts.speak("Hello, I am Odelam.", lang="en", voice="odelam_F1", steps=4)
sf.write("hello.wav", audio, sr)
```

Use `steps=2` for speed or `steps=4` for best quality.

## Voices

| | female | male |
|---|---|---|
| Odelam voices | `odelam_F1` `odelam_F2` `odelam_F3` `odelam_F4` `odelam_F5` `odelam_F6` | `odelam_M1` `odelam_M2` `odelam_M3` `odelam_M4` `odelam_M5` `odelam_M6` `odelam_M7` |
| Classic voices | `F1` `F2` `F3` `F4` `F5` | `M1` `M2` `M3` `M4` `M5` |

Styles: `odelam_F3` cute · `odelam_F4` bubbly · `odelam_F5` sweet · `odelam_F6` natural

## Languages

Arabic, Bulgarian, Croatian, Czech, Danish, Dutch, English, Estonian, Finnish, French, German, Greek, Hindi,
Hungarian, Indonesian, Italian, Japanese, Korean, Latvian, Lithuanian, Polish, Portuguese, Romanian, Russian,
Slovak, Slovenian, Spanish, Swedish, Turkish, Ukrainian, Vietnamese.

## Quality

Word error rate, checked with Whisper-small speech recognition (lower is better).

| language | 2 steps | 4 steps |
|---|---|---|
| English | 0.009 | 0.009 |
| Japanese, Korean, Spanish | 0.135 | 0.102 |
| French | 0.558* | 0.146 |
| Ukrainian | 0.145 | 0.163 |
| German | 0.209 | 0.196 |
| Vietnamese | 0.353 | 0.226 |
| Slovenian | 0.323 | 0.235 |
| Slovak | 0.372 | 0.268 |
| Latvian | 0.568 | 0.524 |

English: 40 short sentences. Others: 12 harder sentences each; Japanese and Korean by character. Part of the error
comes from the speech recogniser itself. *One sentence was misheard by the recogniser. Other languages are not scored yet.

## Licence

Free for personal and research use, and for commercial use up to 100,000 customers. Above that, a paid licence from
Zyot Lab is needed: [codekins.tech](https://codekins.tech). Tell your users the speech is AI-generated.
Full terms: [Odelam terms](ODELAM_LICENSE.md) and [Open RAIL-M](LICENSE).

<sub>Credit: Odelam is a modified, distilled version of Supertonic 3 by Supertone Inc. See [NOTICE](NOTICE.md).</sub>
