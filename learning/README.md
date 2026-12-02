# Learning log: how LLMs are built (MiniMind)

Goal: understand how an LLM is built end to end, well enough to explain it
without notes, and to be a solid base for exploring GPUs and newer LLM ideas.

Rules for this folder:
- Notes are in my own words. No copy-pasting from the README.
- Every experiment states a prediction BEFORE the run, and what happened after.

## Layout
- `notes/`        what I read and what I understood, one file per source file
- `experiments/`  scripts and configs for runs I did
- `results/`      loss curves, logs, outputs

## Week 1 goal (Dec 2 - Dec 6, 2026)
Run a tiny LLM training end to end on my Mac, and explain what happens in one
training step, in my own words.

Done means:
- [ ] a tiny pretrain ran and I have its loss curve
- [ ] notes on `train_pretrain.py`, `lm_dataset.py`, `model_minimind.py`
- [ ] this folder pushed to my fork
- [ ] I can explain: tokens, next-token loss, why loss goes down

## Questions I still have
(add as they come up)
