---
title: 'One-Class SVM Probabilistic Outputs'
date: 2025-12-30
permalink: /posts/One-Class-SVM-Probabilistic-Outputs/
categories: [Coursework]
github: https://github.com/HeZeBang/cs282-project
tags:
  - Machine Learning
  - One-Class SVM
  - Anomaly Detection
  - Probability Calibration
  - Python
---

A group project with Zebang He and Yiyang Tan on calibrated probability outputs for One-Class SVM anomaly detection.

One-Class SVMs are standard tools for anomaly detection, but their outputs are real-valued decision scores rather than calibrated probabilities, which limits risk-aware deployment, threshold selection, and downstream reasoning.

<div align="center">
    <figure>
        <img src="/images/one-class-svm/outlier_methods.png" alt="Comparison of outlier detection methods">
            <figcaption><em>Fig: Outlier detection methods on synthetic 2D datasets — robust covariance, one-class SVM, one-class SVM (SGD), isolation forest, and local outlier factor</em></figcaption>
    </figure>
</div>

&nbsp;

## Background

Platt scaling does not transfer cleanly to the one-class setting. If pseudo-labels are defined by the OC-SVM prediction itself, the labels are a deterministic function of the decision value and maximum-likelihood sigmoid fitting degenerates toward a step function. The one-class tail geometry also does not generally follow a logistic shape, so probability mappings must be designed specifically for OC-SVM score distributions.

## Reproduction

We reproduce the two probability-output mappings proposed by Que and Lin (2024):

- **Binning by Density** — a nonparametric percentile-rank mapping from empirical decision-value distributions.
- **New Gamma Scaling** — a parametric mapping based on a Gamma approximation of regularized decision values.

Both mappings use the boundary constraint `P(inlier | f = 0) = 0.5` and preserve the ranking of decision values. We verify monotonicity and anchor behavior, and provide modular implementations plus benchmark scripts for synthetic and real datasets (Breast Cancer, Digits).

<div align="center">
    <figure>
        <img src="/images/one-class-svm/prob_comparison_base.png" alt="Probability outputs of Binning, New Gamma, and Hybrid">
            <figcaption><em>Fig: Probability surfaces for hard OC-SVM boundary, Binning by Density, New Gamma Scaling, and the Hybrid estimator</em></figcaption>
    </figure>
</div>

&nbsp;

## Extensions

- **Hybrid** — interpolates Binning and Gamma to balance local adaptivity and global smoothness.
- **Robust Gamma Scaling** — reduces sensitivity to extreme decision values using a high-quantile reference and trimmed moment estimation.
- **NS-Stack** — a lightweight learned calibration layer that trains a logistic regression calibrator on OC-SVM-derived features using a held-out calibration set with negative sampling.

Binning, Gamma, Hybrid, and Robust Gamma are monotone transformations of the decision value and therefore preserve ranking. NS-Stack is not restricted to monotone mappings and can also improve AUROC/F1 under the adopted protocol.

<div align="center">
    <figure>
        <img src="/images/one-class-svm/prob_comparison_improved.png" alt="Probability surfaces for Hybrid, Robust Gamma, and NS-Stack">
            <figcaption><em>Fig: Probability surfaces for Hybrid, Robust Gamma Scaling, and NS-Stack</em></figcaption>
    </figure>
</div>

&nbsp;

## Evaluation

We evaluate on synthetic 2D datasets for qualitative visualization, probability-grounded artificial datasets (ART) for quantitative error analysis, and benchmark scripts for real datasets. In the outlier-detection protocol (training sets with 15% noise/outliers), the five synthetic datasets (Blobs, Moons, Uniform) show that NS-Stack consistently lowers Brier score while preserving or slightly improving AUROC/F1.

Mean metrics over five synthetic datasets (lower Brier is better; higher AUC and F1 are better):

| Method | Brier | AUC | F1 |
| --- | ---: | ---: | ---: |
| Binning by Density | 0.1238 | 0.8824 | 0.9009 |
| New Gamma Scaling | 0.1494 | 0.8824 | 0.9009 |
| Hybrid (α = 0.5) | 0.1327 | 0.8824 | 0.9009 |
| Robust Gamma Scaling | 0.1442 | 0.8824 | 0.9009 |
| NS-Stack (ML) | **0.1044** | **0.8919** | **0.9113** |

The learned NS-Stack calibrator consistently improves Brier score across the datasets and can improve detection ranking under the adopted negative-sampling protocol.
