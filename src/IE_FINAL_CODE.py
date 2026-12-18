from PIL import Image
import os
import numpy as np

# =============================
# STEP 1: Load the RGB Image
# =============================
project_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

input_image = os.path.join(project_dir, "data", "input.jpg")
output_dir = os.path.join(project_dir, "results")

os.makedirs(output_dir, exist_ok=True)

image = Image.open(input_image).convert("RGB")
(w, h) = image.size
pixels = list(image.getdata())

print(f"Width: {w}, Height: {h}, Total Pixels: {len(pixels)}")

# ==========================================================
# STEP 2: Chaotic Key Generation (2D Coupled Logistic-Hénon)
# ==========================================================
def coupled_logistic_henon(N, r=3.6, p=1.4, q=0.3, L0=0.452, M0=0.628):
    L = np.zeros(N)
    M = np.zeros(N)
    L[0] = L0
    M[0] = M0

    for n in range(1, N):
        L_val = r * (3 * (q * L[n - 1] + 1)) * (1 - p * L[n - 1]**2 + M[n - 1]) * (1 - (1 - p * L[n - 1]**2 + M[n - 1]))
        M_val = r * (3 * (1 - p * L[n - 1]**2 + M[n - 1]) + 1) * q * L[n - 1] * (1 - q * L[n - 1])

        # Keep values bounded in [0,1]
        L[n] = np.mod(L_val, 1.0)
        M[n] = np.mod(M_val, 1.0)

    # Normalize to 0–255
    L_norm = (L * 255).astype(np.uint8).tolist()
    M_norm = (M * 255).astype(np.uint8).tolist()
    return L_norm, M_norm

num_keys = max(2**16, len(pixels) * 3)
dna_keys, xor_keys = coupled_logistic_henon(num_keys)

# ===========================================
# STEP 3: CLSM Key Generation + Sort Indices
# ===========================================
u = 0.4678
x = [0.1]
for j in range(65536):
    temp = (u * x[-1] * (1 - x[-1])) + ((4 - u) * (np.sin(np.pi * x[-1])) / 4)
    temp %= 1
    temp *= 1e9
    temp %= 65536
    x.append(temp)

cls_keys = [int(val) for val in x[1:]]

# build shuffle keys = sorted indices of CLSM
indexed_keys = list(enumerate(cls_keys))  # (original_index, value)
sorted_keys = sorted(indexed_keys, key=lambda k: k[1])
shuffle_keys = [orig_idx for orig_idx, key_val in sorted_keys]

# ===============================
# STEP 4: DNA Encoding Functions
# ===============================
bin_to_dna = {"00": "A", "01": "G", "10": "C", "11": "T"}
dna_to_bin = {v: k for k, v in bin_to_dna.items()}
dna_addition = {
    ("A", "A"): "A", ("A", "G"): "G", ("A", "C"): "C", ("A", "T"): "T",
    ("G", "A"): "G", ("G", "G"): "C", ("G", "C"): "T", ("G", "T"): "A",
    ("C", "A"): "C", ("C", "G"): "T", ("C", "C"): "A", ("C", "T"): "G",
    ("T", "A"): "T", ("T", "G"): "A", ("T", "C"): "G", ("T", "T"): "C"
}

def byte_to_dna(byte_val):
    binary = format(byte_val, "08b")
    return "".join(bin_to_dna[binary[i:i+2]] for i in range(0, 8, 2))

def dna_to_byte(dna_str):
    binary = "".join(dna_to_bin[base] for base in dna_str)
    return int(binary, 2)

def dna_addition_process(dna1, dna2):
    return "".join(dna_addition[(b1, b2)] for b1, b2 in zip(dna1, dna2))

# ===================================
# STEP 5: Fisher-Yates Shuffle (New)
# ===================================
def fisher_yates_shuffle(pixels, keys):
    shuffled = pixels.copy()
    n = len(shuffled)

    if len(keys) < n:
        keys = (keys * (n // len(keys) + 1))[:n]

    for i in range(n - 1, 0, -1):
        j = keys[i] % (i + 1)
        shuffled[i], shuffled[j] = shuffled[j], shuffled[i]

    return shuffled

# ===========================
# STEP 6: DNA Diffusion
# ===========================
dna_diffused_pixels = []
total_values = len(pixels) * 3
if len(dna_keys) < total_values:
    dna_keys = (dna_keys * (total_values // len(dna_keys) + 1))[:total_values]

key_iter = iter(dna_keys)
for (r, g, b) in pixels:
    r_new = dna_to_byte(dna_addition_process(byte_to_dna(r), byte_to_dna(next(key_iter))))
    g_new = dna_to_byte(dna_addition_process(byte_to_dna(g), byte_to_dna(next(key_iter))))
    b_new = dna_to_byte(dna_addition_process(byte_to_dna(b), byte_to_dna(next(key_iter))))
    dna_diffused_pixels.append((r_new, g_new, b_new))

# ===========================
# STEP 7: Shuffle
# ===========================
confused_pixels = fisher_yates_shuffle(dna_diffused_pixels, shuffle_keys)

# ===========================
# STEP 8: XOR Diffusion
# ===========================
xor_diffused_pixels = []
if len(xor_keys) < total_values:
    xor_keys = (xor_keys * (total_values // len(xor_keys) + 1))[:total_values]

key_iter = iter(xor_keys)
for (r, g, b) in confused_pixels:
    xor_diffused_pixels.append((r ^ next(key_iter), g ^ next(key_iter), b ^ next(key_iter)))

# ===========================
# STEP 9: Save Encrypted Image
# ===========================
final_image = Image.new("RGB", (w, h))
final_image.putdata(xor_diffused_pixels)
final_image_path = os.path.join(output_dir, "final_encrypted_img_2Dmap.tif")
final_image.save(final_image_path)
print("Final encrypted image saved at:", final_image_path)

# =====================================================
# STEP 10: DECRYPTION (Reverse of Encryption)
# =====================================================
# 1. Reverse XOR Diffusion
def xor_reverse(pixels, keys):
    reversed_pixels = []
    key_iter = iter(keys)
    for (r, g, b) in pixels:
        reversed_pixels.append((r ^ next(key_iter), g ^ next(key_iter), b ^ next(key_iter)))
    return reversed_pixels

reversed_xor_pixels = xor_reverse(xor_diffused_pixels, xor_keys)

# 2. Reverse Fisher–Yates Shuffle
def reverse_fisher_yates_shuffle(pixels, keys):
    n = len(pixels)
    indices = list(range(n))

    if len(keys) < n:
        keys = (keys * (n // len(keys) + 1))[:n]

    for i in range(n - 1, 0, -1):
        j = keys[i] % (i + 1)
        indices[i], indices[j] = indices[j], indices[i]

    reversed_pixels = [None] * n
    for i, idx in enumerate(indices):
        reversed_pixels[idx] = pixels[i]

    return reversed_pixels

reversed_shuffle_pixels = reverse_fisher_yates_shuffle(reversed_xor_pixels, shuffle_keys)

# 3. Reverse DNA Diffusion
dna_subtraction = {(cipher, key): plain for (plain, key), cipher in dna_addition.items()}

def reverse_dna_diffusion(pixels, keys):
    recovered = []
    key_iter = iter(keys)
    for (r, g, b) in pixels:
        r_new_dna = "".join(dna_subtraction[(rd, kd)] for rd, kd in zip(byte_to_dna(r), byte_to_dna(next(key_iter))))
        g_new_dna = "".join(dna_subtraction[(gd, kd)] for gd, kd in zip(byte_to_dna(g), byte_to_dna(next(key_iter))))
        b_new_dna = "".join(dna_subtraction[(bd, kd)] for bd, kd in zip(byte_to_dna(b), byte_to_dna(next(key_iter))))
        recovered.append((dna_to_byte(r_new_dna), dna_to_byte(g_new_dna), dna_to_byte(b_new_dna)))
    return recovered

recovered_pixels = reverse_dna_diffusion(reversed_shuffle_pixels, dna_keys)

# 4. Save Decrypted Image
decrypted_image = Image.new("RGB", (w, h))
decrypted_image.putdata(recovered_pixels)
decrypted_image_path = os.path.join(output_dir, "decrypted_img_2Dmap.tif")
decrypted_image.save(decrypted_image_path)

print("Decrypted image saved at:", decrypted_image_path)
