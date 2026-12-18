# chaos-based-image-encryption
Real-time chaos-based RGB image encryption on Raspberry Pi using SHA-256, chaotic maps, DNA diffusion and XOR operations.
# Real-Time Chaos-Based Image Encryption on Edge Devices

A chaos-based RGB image encryption framework designed for secure image processing on resource-constrained edge devices using Raspberry Pi.

## 📌 Project Overview

This project focuses on developing a secure and computationally efficient image encryption system using chaotic maps and DNA-based cryptographic techniques.

The system captures RGB images using a webcam connected to a Raspberry Pi and encrypts them through a multi-stage process involving image-dependent key generation, pixel permutation, and diffusion. The corresponding decryption process reconstructs the original image without information loss.

## 🎯 Objectives

- Develop an image encryption framework using chaotic key generation.
- Generate image-dependent keys using SHA-256 hashing.
- Reduce spatial correlation between adjacent image pixels.
- Implement confusion and diffusion techniques for RGB image encryption.
- Achieve accurate and lossless image decryption.
- Explore real-time implementation on Raspberry Pi hardware.

## ⚙️ System Architecture

The proposed system consists of the following stages:

1. **Image Acquisition:** Capture RGB images using a webcam connected to Raspberry Pi.
2. **Key Generation:** Generate image-dependent seeds using SHA-256 hashing.
3. **Chaotic Sequence Generation:** Utilize coupled chaotic maps to generate encryption key streams.
4. **DNA-Based Diffusion:** Apply DNA encoding and addition-based diffusion to image pixel values.
5. **Pixel Permutation:** Perform Fisher-Yates-based pixel shuffling.
6. **XOR Diffusion:** Apply XOR operations for additional pixel-level transformation.
7. **Decryption:** Reverse the encryption operations to reconstruct the original image.

## 🛠️ Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Hardware | Raspberry Pi 5, Webcam |
| Image Processing | OpenCV, PIL |
| Numerical Computing | NumPy |
| Cryptographic Hashing | SHA-256 |
| Encryption Techniques | Chaotic Maps, DNA Encoding, XOR Diffusion |

## 🔬 Security Analysis

The encryption framework is evaluated using the following image analysis metrics:

- **Histogram Analysis:** Evaluates the distribution of pixel intensities.
- **Information Entropy:** Measures the randomness of encrypted image pixels.
- **Correlation Analysis:** Examines relationships between adjacent pixels in horizontal, vertical and diagonal directions.
- **Noise and Occlusion Analysis:** Studies the effect of image disturbances and partial data loss.

## 📷 Results

The project evaluates the transformation of original RGB images into encrypted images and verifies the reconstruction through the corresponding decryption process.

Add your actual result images here:

| Original Image | Encrypted Image | Decrypted Image |
|---|---|---|
| Add image | Add image | Add image |

## 📁 Repository Structure

```text
chaos-based-image-encryption/
│
├── src/
├── results/
├── hardware/
├── docs/
├── requirements.txt
├── .gitignore
└── README.md
```

## 🚀 Applications

- Secure image transmission in IoT networks
- Edge-based image security
- Privacy-sensitive image processing
- Embedded security applications
- Secure medical and industrial image handling

## 🔮 Future Scope

- Integration with cloud-based secure image transmission.
- Performance optimization for resource-constrained edge devices.
- Evaluation across different image datasets and resolutions.
- Further hardware-level optimization.

## 👨‍💻 Project Focus

**Domains:** Information Security | Image Processing | Cryptography | Embedded Systems | Edge Computing

**Hardware Platform:** Raspberry Pi 5

---

*Note: This repository presents an academic research implementation of a custom image encryption scheme. It should not be considered a replacement for standardized, independently audited encryption algorithms for protecting sensitive data.*

