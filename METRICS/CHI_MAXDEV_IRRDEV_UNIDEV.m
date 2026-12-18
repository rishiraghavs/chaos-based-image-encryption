clc;
clear;
close all;

% ==========================
% STEP 1: Load Images
% ==========================
% Change these paths to your image files
orig = imread("E:\IMAGE ENCRYPTION\CHOOSEN_IMG\Tree.tiff");
enc  = imread("E:\IMAGE ENCRYPTION\final_encrypted_img_2Dmap.tif");

% Convert to double
orig = double(orig);
enc  = double(enc);

% ==========================
% STEP 2: Compute Histograms
% ==========================
% Each channel: Red, Green, Blue (0–255 intensity)
bins = 0:255;

[histR_orig, ~] = imhist(uint8(orig(:,:,1)));
[histG_orig, ~] = imhist(uint8(orig(:,:,2)));
[histB_orig, ~] = imhist(uint8(orig(:,:,3)));

[histR_enc, ~]  = imhist(uint8(enc(:,:,1)));
[histG_enc, ~]  = imhist(uint8(enc(:,:,2)));
[histB_enc, ~]  = imhist(uint8(enc(:,:,3)));

% ==========================
% STEP 3: Expected uniform distribution
% ==========================
total_pixels = numel(enc(:,:,1));
expected_uniform = total_pixels / 256;

% ==========================
% STEP 4: Compute Metrics
% ==========================
fprintf('==============================\n');
fprintf('Red Channel Analysis:\n');
fprintf('==============================\n');
chi_R = sum(((histR_enc - expected_uniform).^2) / expected_uniform);
max_dev_R = max(abs(histR_enc - expected_uniform));
dev_uniform_R = mean(abs(histR_enc - expected_uniform)) / expected_uniform;
irregular_dev_R = std(histR_enc - expected_uniform);

fprintf('Chi-square (Red) = %.4f\n', chi_R);
fprintf('Maximum Deviation (Red) = %.4f\n', max_dev_R);
fprintf('Deviation from Uniform Histogram (Red) = %.6f\n', dev_uniform_R);
fprintf('Irregular Deviation (Red) = %.4f\n\n', irregular_dev_R);

fprintf('==============================\n');
fprintf('Green Channel Analysis:\n');
fprintf('==============================\n');
chi_G = sum(((histG_enc - expected_uniform).^2) / expected_uniform);
max_dev_G = max(abs(histG_enc - expected_uniform));
dev_uniform_G = mean(abs(histG_enc - expected_uniform)) / expected_uniform;
irregular_dev_G = std(histG_enc - expected_uniform);

fprintf('Chi-square (Green) = %.4f\n', chi_G);
fprintf('Maximum Deviation (Green) = %.4f\n', max_dev_G);
fprintf('Deviation from Uniform Histogram (Green) = %.6f\n', dev_uniform_G);
fprintf('Irregular Deviation (Green) = %.4f\n\n', irregular_dev_G);

fprintf('==============================\n');
fprintf('Blue Channel Analysis:\n');
fprintf('==============================\n');
chi_B = sum(((histB_enc - expected_uniform).^2) / expected_uniform);
max_dev_B = max(abs(histB_enc - expected_uniform));
dev_uniform_B = mean(abs(histB_enc - expected_uniform)) / expected_uniform;
irregular_dev_B = std(histB_enc - expected_uniform);

fprintf('Chi-square (Blue) = %.4f\n', chi_B);
fprintf('Maximum Deviation (Blue) = %.4f\n', max_dev_B);
fprintf('Deviation from Uniform Histogram (Blue) = %.6f\n', dev_uniform_B);
fprintf('Irregular Deviation (Blue) = %.4f\n\n', irregular_dev_B);

% ==========================
% STEP 5: Optional - Plot histograms
% ==========================
figure;
subplot(3,2,1); imhist(uint8(orig(:,:,1))); title('Original Red');
subplot(3,2,3); imhist(uint8(orig(:,:,2))); title('Original Green');
subplot(3,2,5); imhist(uint8(orig(:,:,3))); title('Original Blue');

subplot(3,2,2); imhist(uint8(enc(:,:,1))); title('Encrypted Red');
subplot(3,2,4); imhist(uint8(enc(:,:,2))); title('Encrypted Green');
subplot(3,2,6); imhist(uint8(enc(:,:,3))); title('Encrypted Blue');