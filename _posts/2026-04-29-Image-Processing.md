---
title: 'Image Processing'
date: 2026-04-29
permalink: /posts/Image-Processing/
categories: [Coursework]
github: https://github.com/AristurtleHu/Image-Processing
tags:
  - Computer Vision
  - Image Segmentation
  - Feature Detection
  - Morphological Operations
  - Harris Corner Detection
  - SIFT
  - Python
---

A comprehensive collection of hands-on projects in image processing, implemented in Python with Jupyter notebooks.

## Sessions Overview

| Session  | Topic                     | Key Techniques                                                                 |
| -------- | ------------------------- | ------------------------------------------------------------------------------ |
| **BE 1** | Thresholding & Morphology | Binary segmentation, morphological operators, image cleanup                    |
| **BE 2** | Geometric Transformations | Forward/backward mapping, coordinate systems, interpolation methods            |
| **BE 3** | Feature Detection         | Harris corner detection, scale-space blob detection, feature matching          |
| **BE 4** | Bag of Visual Words       | SIFT, KMeans clustering, TF-IDF, spatial pyramid pooling, image classification |

<div align="center">
    <figure>
        <img src="/images/image-processing/crack_result.png" alt="Crack segmentation result">
            <figcaption><em>Fig: Thresholding and morphology example — enhanced image and final segmented crack (BE 1)</em></figcaption>
    </figure>
</div>

&nbsp;

## Session Details

### BE 1 — Thresholding and Mathematical Morphology

- Extracted small/large circles and their boundaries using morphological opening, closing, and connected-component operations.
- Worked on a 20-frame car/rain sequence: grayscale conversion, Otsu thresholding, gray-level top-hat transformation for background reduction, removal of small objects and holes, and comparison of global iterative thresholding with adaptive thresholding (studying the sensitivity of the offset parameter).
- Applied thresholding, enhancement, and morphological cleanup to crack images (<code>defects/crack1..6.png</code>).

### BE 2 — Geometric Transformations

- Implemented forward and backward coordinate mapping, image warping with nearest-neighbor and bilinear interpolation, and geometric transform composition.
- Evaluated reconstructions against the reference image using MSE, PSNR, and SSIM on the parrot test image and associated ground truth.

### BE 3 — Feature Detection

- Implemented Harris corner response and eigenvalue analysis, scale-space blob detection, and feature matching using test scenes.
- Compared keypoint response, localization, and matching behavior across images.

### BE 4 — Bag of Visual Words

- Built the BoVW pipeline from SIFT keypoint descriptors and KMeans visual vocabularies to histogram encoding.
- Added TF-IDF weighting and Spatial Pyramid Pooling (1×1 + 2×2 regions, feature dimension <code>k × 5</code>), and trained SVM classifiers on BreastMNIST (malignant vs benign) and a SUN 10-class scene subset.
- Evaluated classification accuracy, macro-F1, malignant recall under class imbalance, and content-based retrieval with cosine similarity and Precision@5.

## Key Concepts

- **Image Segmentation**: thresholding strategies, morphological operations, region-growing algorithms
- **Geometric Vision**: coordinate transformations, image warping with bilinear interpolation, evaluation metrics (MSE, PSNR, SSIM)
- **Feature Extraction**: Harris corner response, eigenvalue analysis, scale-invariant keypoint detection
- **Visual Recognition**: building BoVW pipelines from scratch, vocabulary learning, similarity-based retrieval, SVM classification

## Quick Start

**Requirements:**
- Python 3.8+
- See <code>requirements.txt</code> or install:

    pip install numpy matplotlib scikit-image opencv-python scikit-learn scipy pandas jupyter

**Run the notebooks:**

Open any notebook in <code>BE_session_*/</code> and execute cells top-to-bottom.

## Repository Structure

    .
    ├── BE_session_1/
    │   ├── BE-Thresholding-Morphology-Student.ipynb
    │   ├── Images/
    │   └── defects/
    ├── BE_session_2/
    │   ├── TD2_login1_login_2.ipynb
    │   ├── parrot.jpg
    │   └── ground_truth.npy
    ├── BE_session_3/
    │   ├── BE3_login1_login_2.ipynb
    │   └── [test images]
    ├── BE_session_4/
    │   ├── BE4_BoVW_student1_student2.ipynb
    │   └── TD4-Student/data-BE4/
    │       ├── breastmnist_128.npz
    │       └── SUN/ (10-class scene subset)
    └── README.md

## Technologies Used

- **Image Processing**: scikit-image, OpenCV (cv2)
- **Numerical Computing**: NumPy, SciPy
- **Machine Learning**: scikit-learn (KMeans, SVM)
- **Visualization**: Matplotlib
- **Development**: Jupyter Notebooks
