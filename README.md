# Odelam TTS

Odelam by Zyot Lab is a distilled version of **Supertonic 3** (c) Supertone Inc. It runs the vector estimator in
**2 or 4 steps**, and adds 9 new voices. It is a modified derivative, not a model trained from scratch.

## Download
The model file is on Hugging Face (it is too large for GitHub):

**[Download Odelam from Hugging Face](https://huggingface.co/hiteshluke/odelam-tts)**

Direct file: [odelam_vector_estimator_2_4step.onnx](https://huggingface.co/hiteshluke/odelam-tts/resolve/main/odelam_vector_estimator_2_4step.onnx) (about 245 MB)

The voice files are in [`voice_styles/`](voice_styles) here and on Hugging Face.

## Use
1. Download [Supertonic 3](https://huggingface.co/Supertone/supertonic-3).
2. Replace `onnx/vector_estimator.onnx` with `odelam_vector_estimator_2_4step.onnx` (same inputs and outputs).
3. Set the step count to 4 (quality) or 2 (speed).
4. Use a voice from `voice_styles/`.

## Measured quality
Word error rate from Whisper-small speech recognition (lower is better), 12 held-out sentences per language.
Small samples; treat as indicative.

| language | 2-step | 4-step |
|---|---|---|
| German | 0.209 | 0.196 |
| French | 0.558 (one outlier sentence) | 0.146 |
| Vietnamese | 0.353 | 0.226 |
| Ukrainian | 0.145 | 0.163 |
| Slovenian | 0.323 | 0.235 |
| Slovak | 0.372 | 0.268 |
| Latvian (weakest) | 0.568 | 0.524 |
| Japanese+Korean+Spanish (ja/ko by character) | 0.135 | 0.102 |

The other languages were used in training but not scored for this release. Speed has not been benchmarked.

### English: original Supertonic 3 vs Odelam
40 short English sentences not used in training, same speech-recognition scoring (word error rate, lower is better).

| model | steps | word error rate | sentences over 20% error |
|---|---|---|---|
| Supertonic 3 (original) | 2 | 0.109 | 7 of 40 |
| Supertonic 3 (original) | 4 | 0.009 | 0 |
| Supertonic 3 (original) | 8 | 0.009 | 0 |
| Supertonic 3 (original) | 32 | 0.009 | 0 |
| Odelam | 2 | 0.009 | 0 |
| Odelam | 4 | 0.009 | 0 |

At 2 steps Odelam matched the original at 4 to 32 steps on this test. At 4 steps it ties the original. The sentences
were short and easy, and wall-clock speed was not measured.

## Voices
19 voices: 9 new Odelam voices and the 10 original Supertonic voices.

### Odelam voices (9)
| file | voice | source recording |
|---|---|---|
| odelam_F1 | female | CC0 recording |
| odelam_F2 | female | LibriVox public-domain recording |
| odelam_M1 | male | LibriVox public-domain recording |
| odelam_M2 | male | LibriVox public-domain recording |
| odelam_M3 | male | LibriVox public-domain recording |
| odelam_M4 | male | LibriVox public-domain recording |
| odelam_M5 | male | LibriVox public-domain recording |
| odelam_M6 | male | LibriVox public-domain recording |
| odelam_M7 | male | LibriVox public-domain recording |

The voices were made from recordings of real people released as public domain / CC0. Do not present a voice as
that person or suggest they endorse anything.

### Original Supertonic voices (10)
`F1` `F2` `F3` `F4` `F5` (female) and `M1` `M2` `M3` `M4` `M5` (male), in `voice_styles/`. These are the unchanged
voice files from [Supertonic 3](https://huggingface.co/Supertone/supertonic-3), (c) Supertone Inc., under Open RAIL-M.
The Odelam additional terms do not apply to them.
The Odelam engine remains under the Odelam terms whichever voice is used.

## Licence
[BigScience Open RAIL-M](LICENSE) plus [Odelam additional terms](ODELAM_LICENSE.md): free up to 100,000 customers (commercial use includes any way of earning money, including advertising);
above that, commercial use needs a paid licence. Speech output must be disclosed as AI-generated.
Not endorsed by Supertone Inc.
