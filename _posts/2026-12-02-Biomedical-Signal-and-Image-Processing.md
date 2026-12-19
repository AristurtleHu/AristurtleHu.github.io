---
title: 'Biomedical Signal and Image Processing'
date: 2026-12-02
permalink: /posts/Biomedical-Signal-and-Image-Processing/
categories: [Coursework]
tags:
  - Biomedical Signal Processing
  - Biomedical Imaging
  - Ultrasound
  - Image Segmentation
  - Wavelet Transform
  - Machine Learning
  - Python
---

A set of homework assignments covering signal processing, image enhancement, denoising, and segmentation for biomedical data.

Several assignments use ultrasound signals and images, alongside general non-ultrasound exercises.

| Assignment | Focus | Repository |
| --- | --- | --- |
| **Signal Analysis & Ultrasound Classification** | Fourier, STFT, and CWT time–frequency analysis; classifying classroom ultrasound recordings of three materials | [Signal-Ultrasound-Analysis](https://github.com/AristurtleHu/Signal-Ultrasound-Analysis) |
| **Enhancement, Super-Resolution & Denoising** | Gamma/stretch/histogram-equalization enhancement, interpolation and optimal blending, and thyroid ultrasound denoising | [Enhancement-Superresolution-Denoising](https://github.com/AristurtleHu/Enhancement-Superresolution-Denoising) |
| **Segmentation** | Canny edge-based segmentation, Chan–Vese active contours, and 5-fold ensemble segmentation of thyroid ultrasound images | [Ultrasound-Segmentation](https://github.com/AristurtleHu/Ultrasound-Segmentation) |

The course projects are in separate posts: [Spinal-Tissue-Classification](/posts/Spinal-Tissue-Classification/) and [Thyroid-Ultrasound](/posts/Thyroid-Ultrasound/).

## Assignment Details

### HW1 — Signal Analysis and Ultrasound Classification

- **Time–frequency analysis:** two 60 MHz signals analyzed with time-domain plots, single-sided FFT spectra, STFT spectrograms at short and long windows, and continuous Morlet wavelet transforms to study the time–frequency resolution trade-off.
- **Ultrasound classification:** classroom ultrasound recordings of three materials (acrylic, sandpaper, kitchen paper; 896 samples at 26.5216 MHz) classified from signal features and decision rules, with 45 reference recordings and withheld Stage 1/Stage 2 sets.

<div align="center">
    <figure>
        <img src="/images/biomedical/ultrasound_features.png" alt="Classroom ultrasound recording features">
            <figcaption><em>Fig: Classroom ultrasound recording classification — reference class distributions and decision plane (HW1 Q3)</em></figcaption>
    </figure>
</div>

### HW2 — Enhancement, Super-Resolution, and Denoising

- **Gray-level enhancement:** gamma correction, percentile contrast stretching, and global histogram equalization on a lunar image, compared with mean, RMS contrast, central span, saturation, occupied levels, and entropy.
- **Interpolation and blending:** nearest-neighbor and bilinear upsampling of a 128×128 image to 512×512, with a derived optimal blending weight minimizing MSE.
- **Thyroid ultrasound denoising:** Gaussian, bilateral, and SRAD filtering compared using ENL, boundary CNR, and boundary β metrics on three cases.

<div align="center">
    <figure>
        <img src="/images/biomedical/thyroid_denoising.png" alt="Thyroid ultrasound denoising comparison">
            <figcaption><em>Fig: Thyroid ultrasound denoising comparison for case01 with ENL, boundary CNR, and β metrics (HW2 Q3)</em></figcaption>
    </figure>
</div>

### HW3 — Segmentation

- **Edge-based segmentation:** a deterministic Canny pipeline on the sea-star image over nine parameter combinations, evaluated with region Dice and boundary F1 (BF score).
- **Active contours:** two-phase Chan–Vese on the Great Lakes image across four initializations and three contour-length weights.
- **Thyroid ultrasound segmentation:** 20 labeled images split into five subject-disjoint folds, with fold pipelines combined by majority vote for four held-out images.

**Sea-star edge-based segmentation:**

<div align="center">
    <figure>
        <img src="/images/biomedical/seastar_segmentation.png" alt="Sea-star edge-based segmentation pipeline">
            <figcaption><em>Fig: Edge-based segmentation pipeline on the sea-star image (HW3 Q1)</em></figcaption>
    </figure>
</div>

**Chan–Vese active contours on the Great Lakes:**

<div align="center">
    <figure>
        <img src="/images/biomedical/lakes_chan_vese.png" alt="Chan-Vese contour evolution on the Great Lakes image">
            <figcaption><em>Fig: Chan–Vese contour evolution on the Great Lakes image with joint-envelope initialization and μ = 0.10 (HW3 Q2)</em></figcaption>
    </figure>
</div>

**Five-fold ensemble thyroid ultrasound segmentation:**

<div align="center">
    <figure>
        <img src="/images/biomedical/thyroid_segmentation.png" alt="Thyroid ultrasound five-fold ensemble segmentation">
            <figcaption><em>Fig: Five-fold ensemble contours and foreground vote maps for the four held-out thyroid ultrasound images (HW3 Q3)</em></figcaption>
    </figure>
</div>
