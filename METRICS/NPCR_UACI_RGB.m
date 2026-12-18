clc;
clear all;
close all;

% Read Original and Encrypted RGB images
a1 = imread("E:\IMAGE ENCRYPTION\CHOOSEN_IMG\PEPPER.tiff");
b1 = imread("E:\IMAGE ENCRYPTION\final_encrypted_img_2Dmap.tif");

a = double(a1);
b = double(b1);

[M,N,C] = size(a);             % M=rows, N=cols, C=channels (3 for RGB)
total_pixels = M * N * C;

%% ---------- NPCR ----------
sum = 0;
for i = 1:M
    for j = 1:N
        for k = 1:C
            if a(i,j,k) ~= b(i,j,k)
                sum = sum + 1;
            end
        end
    end
end
npcr = (sum / total_pixels) * 100

%% ---------- UACI ----------
sum1 = 0;
for i = 1:M
    for j = 1:N
        for k = 1:C
            sum1 = sum1 + abs(a(i,j,k) - b(i,j,k));
        end
    end
end
uaci = (sum1 / (total_pixels * 255)) * 100

%% ---------- Histogram for Encrypted Image (RGB Channels) ----------
figure;
subplot(1,3,1), imhist(uint8(b(:,:,1))); title('Red channel histogram');
subplot(1,3,2), imhist(uint8(b(:,:,2))); title('Green channel histogram');
subplot(1,3,3), imhist(uint8(b(:,:,3))); title('Blue channel histogram');

%% ---------- Entropy for Encrypted Image (RGB Channels) ----------
entropy_R = entropy(uint8(b(:,:,1)))
entropy_G = entropy(uint8(b(:,:,2)))
entropy_B = entropy(uint8(b(:,:,3)))
