---
title: 'Thyroid-Ultrasound'
date: 2026-12-03
permalink: /posts/Thyroid-Ultrasound/
categories: [Coursework]
github: https://github.com/AristurtleHu/Thyroid-Ultrasound
tags:
  - Medical Imaging
  - Ultrasound
  - Image Segmentation
  - Nodule Detection
  - nnU-Net
  - Vision Transformer
  - Python
---

Thyroid ultrasound image analysis covering gland segmentation and nodule detection.

<div align="center">
    <figure>
        <img src="/images/thyroid-ultrasound/task1_examples.png" alt="Thyroid gland segmentation examples">
            <figcaption><em>Fig: Gland segmentation examples for traditional, classical ML, and nnU-Net methods</em></figcaption>
    </figure>
</div>

&nbsp;

## Task 1 — Gland Segmentation

- **Traditional pipeline:** Gaussian smoothing, fixed foreground and border background seeds, random-walker segmentation (`beta = 5000`), morphological opening/closing, small-component removal, and hole filling.
- **Classical ML:** 13 per-pixel features (multi-scale intensity, local standard deviation, gradients, Laplacian, normalized coordinates), histogram gradient boosting trained on 200 foreground and 200 background pixels per image, five fold models, and averaged held-out probability maps thresholded at 0.75.
- **Deep learning:** five-fold 2D nnU-Net with out-of-fold development predictions and a five-model held-out ensemble.

| Method | Dev OOF Dice (mean ± SD) | Dev overall Dice | Dev IoU | Held-out Dice | Held-out IoU |
| --- | ---: | ---: | ---: | ---: | ---: |
| Traditional random walker | 0.623 ± 0.043 | 0.626 | 0.482 | 0.644 | 0.497 |
| Classical ML (gradient boosting) | 0.767 ± 0.022 | 0.769 | 0.638 | 0.783 | 0.654 |
| nnU-Net (five-fold ensemble) | 0.923 ± 0.012 | 0.923 | 0.859 | 0.966 | 0.936 |

## Task 2 — Nodule Detection

A frozen ViT-B/16 encoder extracts CLS, mean-patch, and max-patch tokens to form 2,304-dimensional features. A balanced logistic regression (`C = 0.02`) is fit on standardized features for each fold, with the threshold selected by Youden's index on development reference ROIs (`t = 0.265540`).

<div align="center">
    <figure>
        <img src="/images/thyroid-ultrasound/task2_examples.png" alt="Nodule detection examples">
            <figcaption><em>Fig: Nodule detection examples comparing reference ROIs and nnU-Net predicted ROIs</em></figcaption>
    </figure>
</div>

&nbsp;

| Split | ROI source | AUROC | Sensitivity | Specificity | Accuracy |
| --- | --- | ---: | ---: | ---: | ---: |
| Development OOF | reference | 0.876 | 0.720 | 0.857 | 0.826 |
| Development OOF | nnU-Net | 0.880 | 0.724 | 0.859 | 0.829 |
| Held-out | reference | 0.713 | 0.455 | 0.692 | 0.640 |
| Held-out | nnU-Net | 0.725 | 0.545 | 0.667 | 0.640 |

The held-out nodules are much smaller than the development nodules (median mask area 82 vs 534 pixels), which explains most of the AUROC gap.

## Bonus — ResNet-18 Comparison

An ImageNet-pretrained ResNet-18 trained with horizontal-flip and affine augmentation on the same folds and ROIs is stronger on the held-out set:

<div align="center">
    <figure>
        <img src="/images/thyroid-ultrasound/bonus_cases.png" alt="ViT linear probe vs ResNet-18 cases">
            <figcaption><em>Fig: ViT linear probe and ResNet-18 predictions on representative cases</em></figcaption>
    </figure>
</div>

&nbsp;

| Setting | ViT linear probe | ResNet-18 |
| --- | ---: | ---: |
| Development / reference | 0.876 | 0.842 |
| Development / nnU-Net | 0.880 | 0.809 |
| Held-out / reference | 0.713 | 0.755 |
| Held-out / nnU-Net | 0.725 | 0.783 |
