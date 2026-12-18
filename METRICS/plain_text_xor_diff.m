clc; clear;

% ==============================
% STEP 4: Read encrypted images
% ==============================
C1 = imread("E:\IMAGE ENCRYPTION\final_encrypted_img_2Dmap.tif");
C2 = imread("E:\IMAGE ENCRYPTION\dummy_final_encrypted_img_2Dmap.tif");

C1 = uint8(C1);
C2 = uint8(C2);

% ==============================
% STEP 5: Differential XOR
% ==============================
DX = bitxor(C1, C2);

% ==============================
% STEP 6: Decision
% ==============================
if any(DX(:) ~= 0)
    disp('PASS: Cipher images are DIFFERENT (Differential XOR test passed)');
else
    disp('FAIL: Cipher images are IDENTICAL');
end

% ==============================
% STEP 7: Display & save
% ==============================
figure;
imshow(DX);
title('Differential XOR of Cipher Images');

imwrite(DX, 'cipher_xor.png');
