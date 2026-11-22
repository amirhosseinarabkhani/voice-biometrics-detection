# Persian voice biometrics and spoof detection (MVP) — phase 1

Speaker verification for Persian speech over telephone-banking-like channels, with a liveness (anti-spoofing) module planned in later phases. This repository holds the code, protocol and results of phase 1: data preparation, the FA-EVAL-120 evaluation protocol, channel simulation and the zero-shot baselines.

- Plan, acceptance criteria and data substitutions: `docs/PROJECT_FLOW.md`
- Progress log with all result tables: `docs/PROGRESS.md`
- Current state: `docs/STATE.md`
- Code: `vbd/` (`config`, `data`, `augment`, `metrics`, `sv`, `conditions`, `bootstrap`)
- Protocol files: `data/protocols/`; result tables: `results/reports/`

All code runs on Google Colab; data, models and audio stay on Google Drive and are not part of this repository.
