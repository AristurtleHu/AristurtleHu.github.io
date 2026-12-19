---
title: 'Face-Perception'
date: 2026-05-20
permalink: /posts/Face-Perception/
categories: [Coursework]
github: https://github.com/AristurtleHu/Face-Perception
tags:
  - Face Perception
  - Visual Search
  - Diffusion Decision Model
  - Experimental Psychology
  - Python
---

A pygame reproduction of a visual search study on illusory faces in everyday objects.

The project replicates the visual search paradigm from Keys et al. (2021) and investigates whether illusory faces receive the same search advantage as real faces. The two experiments analyze trial-level behavior with diffusion decision modeling.

## Experiments

| Experiment | Layout | Categories | Trials | Set sizes | Target types |
| --- | --- | --- | --- | --- | --- |
| **Experiment 1** | 8×8 invisible grid, homogeneous distractors | 26 unique object types | 312 | 16, 32, 64 | illusory face (pFace) vs non-face |
| **Experiment 2** | equidistant circular array, heterogeneous distractors | 23 unique object types | 414 | 4, 8, 16 | real face, illusory face, non-face |

Both experiments counterbalance target presence (present/absent), use a 1.6 s target preview, 400–600 ms fixation jitter, 15 s response timeout, and six blocks with breaks. Results are saved per participant as CSV files with trial type, category, target type, set size, presence, accuracy, and reaction time.

## Experimental Pipeline

```text
Instruction screens
  → 6 practice trials
  → main trials (target preview 1.6 s → fixation 0.4–0.6 s → search array until response/timeout)
  → feedback 0.25 s
  → breaks every 52 / 69 trials
  → save results and run manifest
```

## Findings

- Reaction time increases with set size, and target-absent trials are slower than target-present trials.
- Real faces are detected fastest, followed by illusory faces, then non-face objects.
- Diffusion decision modeling (fitted with PyDDM) shows that set-size effects on target-present trials are explained mainly by reduced drift rate, while target-absent trials also involve more conservative decision boundaries.
- Drift-rate hierarchy — real faces > illusory faces > non-face objects — suggests partial recruitment of face-related perceptual processing for illusory faces.

<div align="center">
    <figure>
        <img src="/images/face-perception/rt_by_setsize.png" alt="Reaction time by set size">
            <figcaption><em>Fig: Reaction time by set size for Experiment 1 (top) and Experiment 2 (bottom)</em></figcaption>
    </figure>
</div>

&nbsp;

## Diffusion Decision Modeling

Two model structures were compared for each condition:

- **Model A:** drift rate varies with set size (log function), boundary separation fixed — set-size effects driven by evidence-accumulation efficiency.
- **Model B:** both drift rate and boundary separation vary with set size — evidence efficiency plus response caution.

Target-present trials favor Model A, while target-absent trials favor Model B. Non-decision time captures perceptual and motor delays.

<div align="center">
    <figure>
        <img src="/images/face-perception/experiment_comparison.png" alt="Experiment comparison">
            <figcaption><em>Fig: Mean reaction time and accuracy across the two experiments</em></figcaption>
    </figure>
</div>

&nbsp;

## Code Structure

The runtime lives under `src/` (configuration, trial generation, stimulus rendering, runner, response collection), `viz/` contains plotting and analysis utilities, and `DDM/ddm_fit.py` produces model-comparison tables and simulated-versus-observed RT plots. Aggregated data lives in `results.csv` and per-participant raw data under `output/`.
