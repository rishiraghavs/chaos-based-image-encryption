from PIL import Image
import numpy as np
import os

# =============================
# PATHS (FIXED – RAW STRINGS)
# =============================

plain1_path = r"E:\IMAGE ENCRYPTION\CHOOSEN_IMG\4.Couple.tiff"
plain2_path = r"E:\IMAGE ENCRYPTION\CHOOSEN_IMG\3.Jellly beans.tiff"

cipher1_path = r"E:\IMAGE ENCRYPTION\final_encrypted_img_2Dmap.tif"
cipher2_path = r"E:\IMAGE ENCRYPTION\dummy_final_encrypted_img_2Dmap.tif"

output_dir = r"E:\IMAGE ENCRYPTION"
os.makedirs(output_dir, exist_ok=True)

# =============================
# STEP 1: Read two DIFFERENT plaintext images
# =============================
P1 = np.array(Image.open(plain1_path).convert("RGB"), dtype=np.uint8)
P2 = np.array(Image.open(plain2_path).convert("RGB"), dtype=np.uint8)

# =============================
# STEP 2: Read corresponding encrypted images
# =============================
C1 = np.array(Image.open(cipher1_path).convert("RGB"), dtype=np.uint8)
C2 = np.array(Image.open(cipher2_path).convert("RGB"), dtype=np.uint8)

# =============================
# STEP 3: XOR plaintext images
# =============================
plain_xor = np.bitwise_xor(P1, P2)

# =============================
# STEP 4: XOR encrypted images
# =============================
cipher_xor = np.bitwise_xor(C1, C2)

# =============================
# STEP 5: Save results
# =============================
Image.fromarray(plain_xor).save(os.path.join(output_dir, "plaintext_xor.png"))
Image.fromarray(cipher_xor).save(os.path.join(output_dir, "ciphertext_xor.png"))

print("Plaintext XOR and Ciphertext XOR images saved successfully.")
