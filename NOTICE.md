# NOTICE

Odelam TTS, (c) 2026 Zyot Lab for the modifications. Odelam is a Derivative of Supertonic 3
(https://huggingface.co/Supertone/supertonic-3), Copyright (c) 2026 Supertone Inc., distributed under the
BigScience Open RAIL-M License (see LICENSE). Not endorsed by Supertone Inc.

Modified files (changed by Zyot Lab):
- odelam_vector_estimator_2_4step.onnx: distilled from the original vector_estimator.onnx into a 2/4-step model.
- voice_styles/odelam_*.json: new voices derived from Supertonic 3 voice styles, made from public-domain (LibriVox)
  and CC0 recordings of real people. Do not present a voice as that person or suggest they endorse anything.
  Exception: odelam_F3.json (F1 and F3), odelam_F4.json (F1 and F4) and odelam_F5.json (F3 and F2) are blends of
  Supertonic 3 voice styles, not real people.

Unchanged Supertonic 3 files (the Odelam additional terms do not apply to these files):
- onnx/ (duration predictor, text encoder, vocoder, configuration), on Hugging Face
- voice_styles/F1-F5.json and M1-M5.json

odelam.py follows Supertone's MIT-licensed reference code for text preparation:
Copyright (c) Supertone Inc. Permission is hereby granted, free of charge, to any person obtaining a copy of this
software and associated documentation files (the "Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the
Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions: The
above copyright notice and this permission notice shall be included in all copies or substantial portions of the
Software. THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED
TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT,
TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

Recipients must receive LICENSE, ODELAM_LICENSE.md and this file, and are bound by the use restrictions in Attachment A
of LICENSE. Generated speech must be disclosed as machine-generated.
