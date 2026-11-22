# Where we are

Last updated: 2026-11-22. Full history: `PROGRESS.md`. Plan and rules: `PROJECT_FLOW.md`.

## Done (phase 1: stages S0-S3)
- S0: plan, acceptance criteria, substitution of every self-recorded element by public data or simulation (`PROJECT_FLOW.md`).
- S1: Common Voice 22 Persian (85,644 clips, 93.6 h, 4,247 speakers), ASVspoof 2019 LA, MUSAN and RIRS_NOISES on Drive. FA-EVAL-120 protocol: 120 speakers, 5 speaker-disjoint folds, 5 enrolment + 15 test clips per speaker (`data/protocols/`). Fine-tuning pool of 826 disjoint speakers.
- S2: noise, reverberation and codec simulation (`vbd/augment.py`), deterministic test conditions (`vbd/conditions.py`).
- S3: zero-shot baselines on all conditions. ECAPA-TDNN: clean EER 3.83%, main15 9.67%, simulated call 13.0%; FRR 29.1% at FAR 0.84%. x-vector: main15 26.6%.

## Next
- S4: Persian fine-tuning of ECAPA-TDNN on the pool; duplicate-identity screen between the pool and FA-EVAL-120 first.
- S5-S9: spoof data, countermeasures, fusion, latency and storage, demo and final report (`PROJECT_FLOW.md` section 6).

## To start a session on Colab
```python
from google.colab import drive; drive.mount('/content/drive')
```
```bash
cd /content/drive/MyDrive/voice-biometrics-detection
python -m vbd.bootstrap        # rebuilds /content/work (Common Voice, RIRs, MUSAN, static ffmpeg) from the archives on Drive
```
