# MATLAB-Based Performance and Security Metrics Analysis

This folder contains the MATLAB scripts used to evaluate the statistical properties and reconstruction accuracy of the proposed Chaos-Based RGB Image Encryption and Decryption System.

The MATLAB implementation is used to analyse the original, encrypted, and decrypted images through various image-processing and statistical evaluation metrics.

## 1. Objectives

The MATLAB-based analysis is performed to:

- Evaluate the statistical distribution of encrypted image pixels.
- Measure information entropy in individual RGB channels.
- Analyse the correlation between adjacent pixels.
- Compare the original and encrypted image histograms.
- Verify the accuracy of image reconstruction after decryption.
- Evaluate the statistical behaviour of the encryption algorithm.

## 2. Evaluation Metrics

### 2.1 Histogram Analysis

Histogram analysis examines the frequency distribution of pixel intensity values.

For an 8-bit RGB image, each colour channel contains 256 possible intensity levels (0–255).

The MATLAB code calculates and plots the intensity distribution independently for the Red, Green, and Blue channels.

**Purpose:**
- Compare original and encrypted image distributions.
- Examine the uniformity of encrypted pixel intensities.
- Identify visible statistical differences between the input and encrypted images.

### 2.2 Information Entropy

Information entropy measures the uncertainty of pixel intensity values.

Shannon entropy is calculated using:

\[
H(X)=-\sum_{i=0}^{255}p(x_i)\log_2p(x_i)
\]

Where:
- \(p(x_i)\) represents the probability of intensity value \(x_i\).
- \(H(X)\) represents the information entropy.

For an 8-bit image, the maximum theoretical entropy is 8 bits per channel.

**Purpose:**
- Measure the randomness of pixel intensity distributions.
- Compare the entropy of original and encrypted images.
- Evaluate the statistical characteristics of each RGB channel.

### 2.3 Adjacent Pixel Correlation

Correlation analysis measures the statistical relationship between neighbouring pixels.

The Pearson correlation coefficient is:

\[
r_{xy}=\frac{\operatorname{Cov}(X,Y)}
{\sigma_X\sigma_Y}
\]

The analysis is performed in three directions:

- Horizontal
- Vertical
- Diagonal

**Purpose:**
- Examine neighbouring pixel dependencies.
- Compare the correlation characteristics of original and encrypted images.
- Determine whether encryption reduces linear correlation between adjacent pixels.

Correlation coefficients closer to zero indicate weaker linear relationships.

### 2.4 Mean Squared Error (MSE)

MSE measures the average squared pixel difference between two images.

\[
MSE=\frac{1}{MN}\sum_{i=1}^{M}\sum_{j=1}^{N}
(I_{ij}-D_{ij})^2
\]

Where:
- \(I\) represents the original image.
- \(D\) represents the decrypted image.
- \(M,N\) represent image dimensions.

An MSE of zero indicates exact pixel reconstruction.

### 2.5 Peak Signal-to-Noise Ratio (PSNR)

PSNR evaluates the reconstruction quality of the decrypted image.

\[
PSNR=10\log_{10}\left(\frac{MAX^2}{MSE}\right)
\]

For an 8-bit image, \(MAX=255\).

A higher PSNR indicates greater similarity between the original and decrypted images. When MSE is zero, PSNR is theoretically infinite.

### 2.6 Number of Pixel Change Rate (NPCR)

NPCR measures the percentage of differing pixel positions between two encrypted images obtained from slightly different input images.

\[
NPCR=\frac{1}{MN}\sum_{i=1}^{M}\sum_{j=1}^{N}
D(i,j)\times100
\]

Where \(D(i,j)\) is 1 when corresponding pixels differ and 0 otherwise.

### 2.7 Unified Average Changing Intensity (UACI)

UACI measures the average normalized intensity difference between two encrypted images.

\[
UACI=\frac{1}{MN}\sum_{i=1}^{M}\sum_{j=1}^{N}
\frac{|C_1(i,j)-C_2(i,j)|}{255}\times100
\]

NPCR and UACI are used to examine the sensitivity of the encryption output to small changes in the input image.

These metrics should only be reported when the corresponding differential experiments are performed.

## 3. RGB Channel-Wise Analysis

The evaluation is performed independently for the three colour channels:

- Red (R)
- Green (G)
- Blue (B)

Channel-wise analysis provides a detailed understanding of the statistical properties of the encrypted image.

## 4. MATLAB Implementation

The MATLAB scripts are intended to perform the following operations:

1. Load the original RGB image.
2. Load the corresponding encrypted image.
3. Load the decrypted image for reconstruction analysis.
4. Extract individual RGB channels.
5. Calculate histogram distributions.
6. Compute Shannon entropy.
7. Calculate horizontal, vertical, and diagonal correlation coefficients.
8. Calculate reconstruction metrics such as MSE and PSNR.
9. Perform differential analysis using NPCR and UACI, when applicable.
10. Generate plots and numerical results for evaluation.

## 5. Software Requirements

- MATLAB
- Image Processing Toolbox (if required by the implementation)

## 6. Expected Outputs

The MATLAB implementation may generate:

- Original and encrypted image histogram plots.
- RGB channel-wise entropy values.
- Horizontal correlation scatter plots.
- Vertical correlation scatter plots.
- Diagonal correlation scatter plots.
- MSE and PSNR measurements.
- NPCR and UACI measurements, if implemented.
- Comparative metric tables.

## 7. Purpose of MATLAB Analysis

MATLAB is used as an independent evaluation environment to examine the statistical behaviour of the images generated by the Python-based encryption and decryption implementation.

The generated numerical measurements and graphical results support the experimental evaluation of the proposed image encryption system.

---

**Project:** Chaos-Based RGB Image Encryption and Decryption

**Implementation:** Python

**Evaluation Environment:** MATLAB

**Analysis:** Statistical Image Metrics and Reconstruction Quality
