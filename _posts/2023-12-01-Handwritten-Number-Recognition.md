---
title: 'Handwritten-Number-Recognition'
date: 2023-12-01
permalink: /posts/Handwritten-Number-Recognition/
categories: [Coursework]
github: https://github.com/AristurtleHu/Handwritten-Number-Recognition
tags:
  - Computer Vision
  - KNN
  - Raspberry Pi
  - Embedded Systems
  - Python
---

A real-time handwritten digit recognition system built on a Raspberry Pi.

A camera captures handwritten digits, OpenCV preprocesses the image, a KNN classifier predicts each digit, and the result is shown on a digital tube display.

<div align="center">
    <figure>
        <img src="/images/handwritten/test_input.jpg" alt="Handwritten digit input example">
            <figcaption><em>Fig: Example handwritten digit sequence captured as test input</em></figcaption>
    </figure>
</div>

&nbsp;

## Training Data and Classifier

Training uses <code>DigitsLib/digits.png</code>, a 50×100 grid of 20×20 handwritten digit images (5,000 samples total). The image is converted to grayscale, split with <code>np.hsplit</code>/<code>np.vsplit</code>, flattened to 400-dimensional vectors, and labeled by row (each five rows contain the same digit). An OpenCV <code>KNearest</code> classifier is trained on the data; testing uses the right half of each row (2,500 samples) with <code>k = 3</code>, reporting accuracy over the test set.

<div align="center">
    <figure>
        <img src="/images/handwritten/digits.png" alt="Handwritten digit training samples">
            <figcaption><em>Fig: Training digit samples arranged by class</em></figcaption>
    </figure>
</div>

&nbsp;

## Recognition Pipeline

1. **Capture:** a Raspberry Pi camera module or a still image supplies a photo of handwritten digits.
2. **Grayscale and binarization:** convert to grayscale and threshold (<code>threshold = 85</code>, inverse binary), then apply dilation and morphological opening to clean the strokes.
3. **Segmentation:** <code>image_split_row</code> and <code>image_split_column</code> count foreground pixels per row/column and split the binary image into individual digit regions, handling multiple rows and multiple digits.
4. **Normalization:** pad each digit region to a square, resize to 20×20, and reshape to a 400-float vector.
5. **Classification:** <code>knn.findNearest(..., k=3)</code> predicts each digit label.
6. **Display:** the recognized digit sequence is written to a common-anode digital tube wired to Raspberry Pi GPIO pins.

## Hardware and Software

The project uses a Raspberry Pi with a PiCamera module, a breadboard digital-tube circuit driven through <code>RPi.GPIO</code>, and Python with OpenCV and NumPy. <code>NumDect_CreateTrainSetOPENCV.ipynb</code> builds and saves <code>TrainingData/OPENCV_data.npz</code>, while <code>NumDect_ProcessRealImage.ipynb</code> captures/loads an image, segments digits, runs KNN, and drives the display via helper functions in <code>my_function.py</code>.
