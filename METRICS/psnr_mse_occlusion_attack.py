from PIL import Image
import numpy as np
import os
from skimage.metrics import peak_signal_noise_ratio as psnr
from skimage.metrics import mean_squared_error as mse

# Paths
original_path = r"E:\IMAGE ENCRYPTION\decrypted_img_2Dmap.tif"
occlusion_dir = r"E:\IMAGE ENCRYPTION\CHOOSEN_IMG\occlusion\TREE"

# Load original image
original = np.array(Image.open(original_path).convert('RGB').resize((256, 256)))

# List all occluded images in folder
occluded_images = [f for f in os.listdir(occlusion_dir) if f.endswith('.tif')]

print("Calculating MSE and PSNR for occluded images:")

for img_name in occluded_images:
    occluded_path = os.path.join(occlusion_dir, img_name)
    occluded = np.array(Image.open(occluded_path).convert('RGB').resize((256, 256)))

    mse_val = mse(original, occluded)
    psnr_val = psnr(original, occluded, data_range=255)  # RGB 8-bit images

    print(f"{img_name}: MSE = {mse_val:.2f}, PSNR = {psnr_val:.2f} dB")
