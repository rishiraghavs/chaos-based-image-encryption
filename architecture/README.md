# System Architecture and Block Diagrams

This folder presents the system architecture and processing flow of the proposed **Chaos-Based RGB Image Encryption and Decryption System**.

The architecture illustrates how an input RGB image is processed through chaotic key generation, DNA-based diffusion, pixel permutation, and XOR diffusion to produce an encrypted image. The decryption architecture demonstrates the corresponding reverse operations to recover the original image.

## 1. Overall System Architecture

The system consists of two major phases:

- **Encryption:** Converts the original RGB image into an encrypted image using chaotic sequences and multiple transformation stages.
- **Decryption:** Reverses the encryption operations to reconstruct the original RGB image.

The system uses chaotic key generation and multiple encryption stages to provide confusion and diffusion in the image data.

## 2. Encryption Flow

The encryption process consists of the following stages:

1. **Input Image Acquisition:** The input image is loaded and converted into RGB format.
2. **Chaotic Key Generation:** A 2D Coupled Logistic–Hénon map generates DNA and XOR key sequences.
3. **CLSM-Based Permutation Key Generation:** CLSM generates chaotic values that are sorted to obtain pixel-shuffling indices.
4. **DNA Encoding:** RGB pixel values are converted into DNA sequences using a predefined binary-to-DNA mapping.
5. **DNA Diffusion:** DNA addition is performed between the image DNA sequences and generated DNA keys.
6. **Pixel Permutation:** Fisher–Yates shuffling rearranges the pixel positions.
7. **XOR Diffusion:** XOR operations are applied using the generated XOR key sequence.
8. **Encrypted Image Output:** The final encrypted RGB image is generated and saved.

## 3. Decryption Flow

The decryption process applies the inverse operations in reverse order:

1. **Encrypted Image Input:** The encrypted RGB image is used as the input.
2. **Reverse XOR Diffusion:** XOR operations are applied again using the same key sequence.
3. **Reverse Pixel Permutation:** The original pixel arrangement is reconstructed using the inverse shuffling operation.
4. **Reverse DNA Diffusion:** DNA subtraction is performed to recover the original DNA sequences.
5. **DNA-to-Binary Conversion:** Recovered DNA sequences are converted back into their corresponding pixel values.
6. **Image Reconstruction:** The recovered RGB pixels are arranged to reconstruct the original image.

## 4. Chaotic Key Generation

The proposed implementation uses two chaotic sequence-generation mechanisms:

### 2D Coupled Logistic–Hénon Map

This map generates two key sequences:

- DNA key sequence for DNA-based diffusion.
- XOR key sequence for XOR diffusion.

### Coupled Logistic–Sine Map (CLSM)

The CLSM generates chaotic values that are sorted to derive the indices used for pixel permutation.

## 5. Processing Techniques

| Technique | Purpose |
|---|---|
| 2D Coupled Logistic–Hénon Map | Chaotic key generation |
| CLSM | Pixel permutation key generation |
| DNA Encoding | Binary-to-DNA representation |
| DNA Addition | DNA-based pixel diffusion |
| Fisher–Yates Shuffle | Pixel permutation |
| XOR Diffusion | Additional pixel-value transformation |
| Reverse Operations | Original image reconstruction |

## 6. Output

The system produces two main outputs:

- **Encrypted Image:** The transformed RGB image.
- **Decrypted Image:** The reconstructed image obtained through the reverse encryption operations.

The encryption and decryption stages are designed to recover the original pixel values when the same keys and parameters are used.

---

**Project:** Chaos-Based Image Encryption and Decryption

**Implementation:** Python, NumPy and Pillow

**Purpose:** Academic and research-oriented image security implementation.
