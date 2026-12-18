# Image Encryption and Decryption Source Code

This folder contains the Python implementation of the proposed chaos-based RGB image encryption and decryption system.

## Overview

The implementation uses chaotic key generation, DNA-based diffusion, pixel permutation, and XOR diffusion to encrypt RGB images. The corresponding reverse operations are performed to recover the original image.

## Encryption Process

The encryption algorithm consists of the following stages:

1. **RGB Image Loading:** Reads the input image and converts it into RGB format.
2. **Chaotic Key Generation:** Generates encryption keys using a 2D Coupled Logistic–Hénon map.
3. **CLSM Key Generation:** Generates chaotic values and derives sorting indices for pixel shuffling.
4. **DNA Encoding:** Converts pixel values into DNA bases using a predefined binary-to-DNA mapping.
5. **DNA Diffusion:** Applies DNA addition using the generated chaotic keys.
6. **Pixel Shuffling:** Performs Fisher–Yates-based pixel permutation.
7. **XOR Diffusion:** Applies XOR operations using the generated chaotic keys.
8. **Encrypted Image Generation:** Saves the resulting encrypted RGB image.

## Decryption Process

The original image is recovered by reversing the encryption operations:

1. Reverse XOR diffusion.
2. Reverse Fisher–Yates pixel shuffling.
3. Reverse DNA diffusion using DNA subtraction.
4. Reconstruct and save the decrypted RGB image.

## Technologies Used

- Python
- NumPy
- Pillow (PIL)
- Chaotic Maps
- DNA Encoding and Diffusion
- XOR Operations
- Fisher–Yates Shuffle

## Source File

| File | Description |
|---|---|
| `IE_FINAL_CODE.py` | Contains the complete RGB image encryption and decryption implementation. |

## Execution

Install the required Python libraries:

```bash
pip install numpy pillow
```

Run the implementation:

```bash
python IE_FINAL_CODE.py
```

Ensure that the input image path is configured correctly before execution.

## Output

The implementation generates:

- Encrypted RGB image: `final_encrypted_img_2Dmap.tif`
- Recovered RGB image: `decrypted_img_2Dmap.tif`

Both output images are saved in the configured output directory.

## Project Note

This implementation is developed for academic and research purposes as part of a chaos-based image encryption project.
