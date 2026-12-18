#cropping_attack_with_your_decrypt.py
import os
import numpy as np
from PIL import Image
from skimage.metrics import peak_signal_noise_ratio as psnr
from skimage.metrics import structural_similarity as ssim
from scipy.stats import entropy as sc_entropy
from math import log2

# -------------------------
# USER CONFIG - set paths
# -------------------------
orig_path = r"E:\IMAGE ENCRYPTION\CHOOSEN_IMG\MANDRIL.tiff"           # plaintext
enc_path  = r"E:\IMAGE ENCRYPTION\final_encrypted_img_2Dmap.tif" # ciphertext
output_dir = r"./crop_attack_results"
os.makedirs(output_dir, exist_ok=True)

# -------------------------
# Helper: convert PIL image -> list of (r,g,b) tuples and back
# -------------------------
def pil_to_pixels(img):
    arr = np.asarray(img)
    h, w = arr.shape[:2]
    flat = arr.reshape(-1, arr.shape[2]) if arr.ndim==3 else arr.reshape(-1,1)
    return [tuple(int(x) for x in px) for px in flat], (w, h), arr.shape[2] if arr.ndim==3 else 1

def pixels_to_pil(pixels, size):
    w, h = size
    arr = np.array(pixels, dtype=np.uint8).reshape((h, w, 3))
    return Image.fromarray(arr, mode="RGB")

# -------------------------
# IMPORTANT:
# Insert / ensure your decryption functions and dependent helpers are defined here
# (or import them). The script expects the following to exist in scope:
#   - xor_reverse(pixels, keys)
#   - reverse_fisher_yates_shuffle(pixels, keys)
#   - reverse_dna_diffusion(pixels, keys)
#   - xor_keys, shuffle_keys, dna_keys
#   - byte_to_dna, dna_to_byte, dna_addition  (required by your reverse_dna_diffusion)
#
# You already pasted definitions for xor_reverse, reverse_fisher_yates_shuffle,
# and reverse_dna_diffusion in the conversation; make sure they are present in this file.
# -------------------------

# Example guard: if any of the required names are missing, raise a helpful error.
required_names = ["xor_reverse", "reverse_fisher_yates_shuffle", "reverse_dna_diffusion",
                  "xor_keys", "shuffle_keys", "dna_keys"]
missing = [name for name in required_names if name not in globals()]
if missing:
    raise RuntimeError(
        "Missing definitions required for decryption: {}\n"
        "Please paste or import your xor_reverse, reverse_fisher_yates_shuffle, "
        "reverse_dna_diffusion and the key arrays (xor_keys, shuffle_keys, dna_keys)."
        .format(", ".join(missing))
    )

# -------------------------
# Metric helpers
# -------------------------
def channel_correlation(imgA, imgB):
    # imgA and imgB are numpy arrays HxWx3 (uint8)
    corrs = []
    for ch in range(3):
        a = imgA[:,:,ch].ravel().astype(np.float64)
        b = imgB[:,:,ch].ravel().astype(np.float64)
        # if constant arrays, corr2d may fail; handle that
        if a.std() == 0 or b.std() == 0:
            corrs.append(0.0)
        else:
            corrs.append(np.corrcoef(a, b)[0,1])
    return np.mean(corrs), corrs

def img_entropy(img_gray):
    # img_gray: 2D uint8
    hist, _ = np.histogram(img_gray.ravel(), bins=256, range=(0,255), density=True)
    # small epsilon to avoid log2(0)
    hist = hist + 1e-12
    return float(-(hist * np.log2(hist)).sum())

# -------------------------
# Load images
# -------------------------
orig_pil = Image.open(orig_path).convert("RGB")
enc_pil  = Image.open(enc_path).convert("RGB")

orig_arr = np.asarray(orig_pil)
enc_arr  = np.asarray(enc_pil)

if orig_arr.shape != enc_arr.shape:
    raise RuntimeError("Original and encrypted images must be same size. Resize or check files.")

H, W = orig_arr.shape[:2]
print(f"Loaded images: {W}x{H}")

# -------------------------
# Cropping experiments setup
# -------------------------
crop_fracs = [0.05, 0.10, 0.25, 0.50]  # fraction of area to crop
positions = ['center','top-left','top-right','bottom-left','bottom-right','random']

# We'll store results
results = []

# -------------------------
# Main experiment loop
# -------------------------
for frac in crop_fracs:
    for pos in positions:
        crop_area = int(round(frac * H * W))
        # choose approx squareish crop preserving aspect ratio
        crop_h = max(1, int(round(np.sqrt(crop_area * (H/W)))))
        crop_w = max(1, int(round(crop_area / crop_h)))
        crop_h = min(crop_h, H)
        crop_w = min(crop_w, W)

        if pos == 'center':
            row1 = (H - crop_h) // 2
            col1 = (W - crop_w) // 2
        elif pos == 'top-left':
            row1, col1 = 0, 0
        elif pos == 'top-right':
            row1, col1 = 0, W - crop_w
        elif pos == 'bottom-left':
            row1, col1 = H - crop_h, 0
        elif pos == 'bottom-right':
            row1, col1 = H - crop_h, W - crop_w
        elif pos == 'random':
            row1 = np.random.randint(0, H - crop_h + 1)
            col1 = np.random.randint(0, W - crop_w + 1)
        else:
            row1, col1 = 0, 0

        row2 = row1 + crop_h
        col2 = col1 + crop_w

        # Apply crop to a copy of encrypted image
        enc_cropped = enc_arr.copy()
        # Option A: set to zeros (simulate lost block)
        enc_cropped[row1:row2, col1:col2, :] = 0
        # Option B (alternative): fill with random noise:
        # enc_cropped[row1:row2, col1:col2, :] = np.random.randint(0,256,(crop_h,crop_w,3), dtype=np.uint8)

        # Convert to pixel list as your functions expect
        flat_pixels = [tuple(px) for px in enc_cropped.reshape(-1,3).tolist()]

        # ---- Run your decryption pipeline ----
        try:
            # Step 1: reverse XOR diffusion
            after_xor = xor_reverse(flat_pixels, xor_keys)

            # Step 2: reverse Fisher-Yates shuffle
            after_shuffle = reverse_fisher_yates_shuffle(after_xor, shuffle_keys)

            # Step 3: reverse DNA diffusion
            recovered_pixels = reverse_dna_diffusion(after_shuffle, dna_keys)

            # Reconstruct decrypted PIL image
            dec_pil = pixels_to_pil(recovered_pixels, (W, H))
            dec_arr = np.asarray(dec_pil)

            # Compute metrics
            psnr_val = psnr(orig_arr, dec_arr, data_range=255)
            try:
                ssim_val = ssim(orig_arr, dec_arr, multichannel=True, data_range=255)
            except Exception:
                ssim_val = float('nan')

            mean_corr, channel_corrs = channel_correlation(orig_arr, dec_arr)
            ent_dec = img_entropy(np.dot(dec_arr[...,:3], [0.2989, 0.5870, 0.1140]).astype(np.uint8))

            # Save example decrypted image
            fname = f"dec_frac{int(frac*100)}_{pos}.png"
            dec_pil.save(os.path.join(output_dir, fname))

            results.append({
                "frac": frac,
                "pos": pos,
                "crop_box": (row1, col1, row2, col2),
                "psnr": float(psnr_val),
                "ssim": float(ssim_val) if not np.isnan(ssim_val) else None,
                "mean_corr": float(mean_corr),
                "channel_corrs": [float(x) for x in channel_corrs],
                "entropy_dec": float(ent_dec),
                "out_img": fname
            })

            print(f"Frac={frac:.2f} Pos={pos:11s} PSNR={psnr_val:7.2f} dB  SSIM={ssim_val:6.4f}  Corr={mean_corr:6.4f}  Ent={ent_dec:6.4f}")

        except Exception as e:
            # If decryption fails, record failure and continue
            print(f"Frac={frac:.2f} Pos={pos:11s}  DECRYPTION FAILED: {e}")
            results.append({
                "frac": frac,
                "pos": pos,
                "crop_box": (row1, col1, row2, col2),
                "psnr": None,
                "ssim": None,
                "mean_corr": None,
                "channel_corrs": None,
                "entropy_dec": None,
                "out_img": None,
                "error": str(e)
            })
            continue

# -------------------------
# Summary save
# -------------------------
import json
with open(os.path.join(output_dir, "crop_attack_summary.json"), "w") as f:
    json.dump(results, f, indent=2)

print("\nAll experiments done. Results and example decrypted images saved to:", output_dir)
