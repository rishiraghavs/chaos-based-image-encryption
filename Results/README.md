# Experimental Results and Security Analysis

This folder contains the experimental outputs and performance evaluation of the proposed Chaos-Based RGB Image Encryption and Decryption System.

The encryption performance is evaluated using statistical image analysis techniques to examine pixel distribution, information randomness, and relationships between adjacent pixels.

The evaluation includes:

- Image encryption and decryption results
- Histogram analysis
- Information entropy analysis
- Adjacent pixel correlation analysis
- Image quality and reconstruction analysis
- Statistical security evaluation

---

## 1. Image Encryption and Decryption Results

The encryption and decryption stages are evaluated using an RGB input image.

The original image is transformed into an encrypted image through chaotic key generation, DNA-based diffusion, pixel permutation, and XOR diffusion.

The decryption process applies the corresponding inverse operations to reconstruct the original image.

### Evaluation

The following aspects are examined:

- Visual difference between the original and encrypted images.
- Distribution of pixel intensities in the encrypted image.
- Recovery of the original image after decryption.
- Pixel-wise equality between the original and decrypted images.

### Mean Squared Error (MSE)

MSE measures the average squared difference between corresponding pixels of two images.

\[
MSE=\frac{1}{MN}\sum_{i=1}^{M}\sum_{j=1}^{N}
(I_{ij}-D_{ij})^2
\]

Where:

- \(M,N\) are the image dimensions.
- \(I_{ij}\) represents the original pixel value.
- \(D_{ij}\) represents the decrypted pixel value.

A lower MSE indicates better reconstruction. For exact lossless recovery, MSE should be zero.

### Peak Signal-to-Noise Ratio (PSNR)

PSNR measures the similarity between the original and decrypted images.

\[
PSNR=10\log_{10}\left(\frac{MAX^2}{MSE}\right)
\]

For an 8-bit image, \(MAX=255\).

When MSE is zero, PSNR is theoretically infinite, indicating exact reconstruction.

---

## 2. Histogram Analysis

A histogram represents the frequency distribution of pixel intensity values in an image.

For an 8-bit RGB image, each colour channel contains intensity values ranging from 0 to 255.

The histogram analysis is performed independently for the Red, Green, and Blue channels.

### Histogram Calculation

The frequency of an intensity value \(k\) is calculated as:

\[
H(k)=\sum_{i=1}^{M}\sum_{j=1}^{N}
\mathbf{1}(I_{ij}=k)
\]

Where:

- \(H(k)\) is the frequency of intensity value \(k\).
- \(I_{ij}\) is the pixel intensity.
- \(\mathbf{1}\) is an indicator function.

### Analysis

The histograms of the original and encrypted images are compared.

**Original Image:**
- Usually exhibits a non-uniform intensity distribution.
- Certain intensity ranges may occur more frequently.
- The distribution depends on the image content.

**Encrypted Image:**
- Ideally exhibits a more uniform intensity distribution.
- Original visual patterns should not be evident from the intensity distribution.
- The three colour channels are analysed independently.

A relatively uniform encrypted-image histogram indicates reduced direct statistical similarity to the original image. However, histogram uniformity alone does not establish encryption security.

---

## 3. Information Entropy Analysis

Information entropy measures the uncertainty or randomness of pixel intensity values in an image.

It is used to evaluate the statistical distribution of pixel values in the encrypted image.

### Shannon Entropy Formula

\[
H(X)=-\sum_{i=0}^{255}p(x_i)\log_2 p(x_i)
\]

Where:

- \(H(X)\) represents information entropy.
- \(p(x_i)\) is the probability of intensity value \(x_i\).
- The summation considers all 256 possible intensity values.

For an 8-bit image, the maximum theoretical entropy is:

\[
H_{\max}=\log_2(256)=8\text{ bits}
\]

### Analysis

- Lower entropy indicates a more predictable intensity distribution.
- Higher entropy indicates greater uncertainty in the pixel intensity distribution.
- An encrypted image with entropy close to 8 bits per channel indicates a highly distributed intensity histogram.

Entropy is calculated separately for the Red, Green, and Blue channels to evaluate their individual statistical distributions.

A value close to 8 is desirable, but entropy alone cannot establish resistance to cryptographic attacks.

---

## 4. Adjacent Pixel Correlation Analysis

Natural images generally contain strong relationships between neighbouring pixels because nearby regions often have similar colour and intensity values.

Encryption should reduce these visible statistical relationships.

Correlation analysis is performed between adjacent pixels in three directions:

1. Horizontal correlation
2. Vertical correlation
3. Diagonal correlation

### Pearson Correlation Coefficient

\[
r_{xy}=
\frac{\operatorname{Cov}(X,Y)}
{\sigma_X\sigma_Y}
\]

Where:

- \(X\) represents the intensity values of selected pixels.
- \(Y\) represents the intensity values of their adjacent pixels.
- \(\operatorname{Cov}(X,Y)\) is their covariance.
- \(\sigma_X,\sigma_Y\) are their standard deviations.

The correlation coefficient lies between:

\[
-1\leq r_{xy}\leq 1
\]

### Interpretation

| Correlation value | Interpretation |
|---|---|
| Close to +1 | Strong positive correlation |
| Close to -1 | Strong negative correlation |
| Close to 0 | Weak linear correlation |

**Original Image:**

Natural images generally exhibit strong positive correlation between neighbouring pixels.

**Encrypted Image:**

The correlation coefficients are expected to approach zero in the horizontal, vertical, and diagonal directions.

This indicates that neighbouring encrypted pixel values have little linear correlation.

---

## 5. Differential and Statistical Evaluation

The encrypted output can also be examined through additional statistical measurements.

### Number of Pixel Change Rate (NPCR)

NPCR measures the percentage of pixels that change between two encrypted images generated from slightly different input images.

\[
NPCR=\frac{1}{MN}\sum_{i=1}^{M}\sum_{j=1}^{N}D(i,j)\times100
\]

Where:

\[
D(i,j)=
\begin{cases}
0,& C_1(i,j)=C_2(i,j)\\
1,& C_1(i,j)\neq C_2(i,j)
\end{cases}
\]

Here, \(C_1\) and \(C_2\) represent the two encrypted images.

### Unified Average Changing Intensity (UACI)

UACI measures the average intensity difference between two encrypted images.

\[
UACI=\frac{1}{MN}\sum_{i=1}^{M}\sum_{j=1}^{N}
\frac{|C_1(i,j)-C_2(i,j)|}{255}\times100
\]

These measurements are useful for evaluating how encryption outputs respond to small changes in the input image. They should be reported only when the corresponding differential experiments have actually been performed.

---

## 6. Decryption Accuracy

The decryption stage is evaluated by comparing the reconstructed image with the original input image.

The following measurements are considered:

- Pixel-wise equality
- Mean Squared Error (MSE)
- Peak Signal-to-Noise Ratio (PSNR)

For a lossless encryption and decryption process:

\[
I_{\text{original}}=I_{\text{decrypted}}
\]

The expected result is:

\[
MSE=0
\]

This confirms exact pixel reconstruction when the correct keys, parameters, and inverse operations are used.

---

## 7. Results and Observations

The experimental results are analysed to understand the statistical behaviour of the proposed encryption algorithm.

| Evaluation parameter | Expected observation |
|---|---|
| Histogram | More uniform intensity distribution |
| Information entropy | Close to 8 bits per channel |
| Horizontal correlation | Close to zero |
| Vertical correlation | Close to zero |
| Diagonal correlation | Close to zero |
| Decryption MSE | Zero for exact recovery |
| Decryption PSNR | Infinite for exact recovery |

Actual experimental measurements should be reported separately for each test image and colour channel wherever applicable.

---

## 8. Conclusion

The statistical evaluation examines the effectiveness of the proposed chaos-based image encryption implementation through histogram distribution, information entropy, adjacent pixel correlation, and image reconstruction measurements.

The analysis helps identify changes in pixel statistics after encryption and verifies whether the original image can be recovered through the corresponding decryption process.

These measurements provide an experimental assessment of the implementation but do not, by themselves, constitute a complete cryptographic security proof.

---

**Project:** Chaos-Based RGB Image Encryption and Decryption

**Implementation:** Python, NumPy and Pillow

**Evaluation:** Statistical Image Analysis and Decryption Accuracy
