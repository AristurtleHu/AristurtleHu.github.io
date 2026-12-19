---
title: 'Spinal-Tissue-Classification'
date: 2026-10-06
permalink: /posts/Spinal-Tissue-Classification/
categories: [Coursework]
github: https://github.com/AristurtleHu/Spinal-Tissue-Classification
tags:
  - Biomedical Signal Processing
  - Ultrasound
  - Wavelet Transform
  - Machine Learning
  - Vision Transformer
  - Python
---

Spinal tissue classification from ultrasound signals using wavelet features and machine learning.

The pipeline combines interpretable statistical rules, classical classifiers, and a 1D Vision Transformer.

## Dataset and Preprocessing

- Ultrasound signals recorded with a 16-element transducer; every three consecutive elements form one beam, giving 14 signals of 896 samples per biological sample at `fs = 75 MHz`.
- Four classes: spinal cord, nucleus pulposus, adipose tissue, and nerve root.
- 506 training, 126 validation, and 126 test biological samples (7,084 / 1,764 / 1,764 signals).
- Signals normalized from `[0, 255]` around the DC offset to `[-1, 1]`; all 14 beams from one sample stay in the same fold to prevent leakage.

<div align="center">
    <figure>
        <img src="/images/spinal-tissue-classification/box_task1_features.png" alt="DWT statistical features by tissue type">
            <figcaption><em>Fig: DWT statistical features by tissue type (training signals)</em></figcaption>
    </figure>
</div>

&nbsp;

## Feature Extraction

A Daubechies-4 (db4) discrete wavelet transform at decomposition level 5 splits each signal into six sub-bands. Six statistics per sub-band (mean, variance, median, kurtosis, RMS, skewness) give a 36-dimensional feature vector per signal. Features from the finest detail bands (cD1/cD2) carry most of the discriminative information.

## Tasks

### Task 1 — Interpretable Statistical Rule

A shallow decision tree maps statistical features to tissue classes through explicit thresholds. The depth and class weighting are selected by sample-level stratified five-fold cross-validation; signal predictions are aggregated per sample by majority voting.

- Test sample-level accuracy: **83.3%** (sensitivity 0.8333, specificity 0.9444).

<div align="center">
    <figure>
        <img src="/images/spinal-tissue-classification/tree_task1.png" alt="Decision tree rule for spinal tissue classification">
            <figcaption><em>Fig: Interpretable decision-tree rule learned for Task 1</em></figcaption>
    </figure>
</div>

&nbsp;

### Task 2 — Classical Machine Learning

Several classifiers are compared under the same sample-level, subject-disjoint folds. An SVM with `C = 100` performs best, reaching **0.9506 ± 0.0207** cross-validation sample-level accuracy and **95.2%** on the test set after retraining.

<div align="center">
    <figure>
        <img src="/images/spinal-tissue-classification/cm_task2_test.png" alt="SVM confusion matrix on the test set">
            <figcaption><em>Fig: SVM confusion matrix on the test set (Task 2)</em></figcaption>
    </figure>
</div>

&nbsp;

### Task 3 — Vision Transformer

- The provided 1D ViT (896-point input, patch size 7, dim 512, depth 8, 10 heads, dropout 0.15) reaches **96.8%** test sample-level accuracy, but its checkpoint overlaps 88 of 126 validation and test samples, so this score is a diagnostic reference rather than an independent estimate.
- An independently trained ViT using the same architecture and clean train/validation/test splits also reaches **96.8%** test sample-level accuracy, confirming that the deep model matches the tuned classical SVM (**95.2%**) while remaining much more expensive.

Adipose tissue is the hardest class because it has the fewest samples and overlaps with nucleus pulposus and nerve-root signatures.
