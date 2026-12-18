clc;
clear all;
close all;

% ===============================
% Load Original and Encrypted Images
% ===============================
I1 = imread("E:\IMAGE ENCRYPTION\CHOOSEN_IMG\PEPPER.tiff");   % Plain image
I2 = imread("E:\IMAGE ENCRYPTION\final_encrypted_img_2Dmap.tif");   % Cipher image

A1 = im2double(I1);
A2 = im2double(I2);

% ===============================
% Split into RGB channels
% ===============================
R1 = A1(:,:,1); G1 = A1(:,:,2); B1 = A1(:,:,3);   % Original
R2 = A2(:,:,1); G2 = A2(:,:,2); B2 = A2(:,:,3);   % Encrypted

% ==================================================
% Function to compute correlations
% ==================================================
corrCalc = @(M) struct( ...
    'H', corrcoef(M(:,1:end-1), M(:,2:end)), ...
    'V', corrcoef(M(1:end-1,:), M(2:end,:)), ...
    'D', corrcoef(M(1:end-1,1:end-1), M(2:end,2:end)), ...
    'Entropy', entropy(M) );

% Compute for original
resR1 = corrCalc(R1); resG1 = corrCalc(G1); resB1 = corrCalc(B1);

% Compute for encrypted
resR2 = corrCalc(R2); resG2 = corrCalc(G2); resB2 = corrCalc(B2);

% ==================================================
% Display Results
% ==================================================
disp('--- ORIGINAL IMAGE ---');
fprintf('Red   H=%.4f V=%.4f D=%.4f Entropy=%.4f\n', resR1.H(1,2), resR1.V(1,2), resR1.D(1,2), resR1.Entropy);
fprintf('Green H=%.4f V=%.4f D=%.4f Entropy=%.4f\n', resG1.H(1,2), resG1.V(1,2), resG1.D(1,2), resG1.Entropy);
fprintf('Blue  H=%.4f V=%.4f D=%.4f Entropy=%.4f\n\n', resB1.H(1,2), resB1.V(1,2), resB1.D(1,2), resB1.Entropy);

disp('--- ENCRYPTED IMAGE ---');
fprintf('Red   H=%.4f V=%.4f D=%.4f Entropy=%.4f\n', resR2.H(1,2), resR2.V(1,2), resR2.D(1,2), resR2.Entropy);
fprintf('Green H=%.4f V=%.4f D=%.4f Entropy=%.4f\n', resG2.H(1,2), resG2.V(1,2), resG2.D(1,2), resG2.Entropy);
fprintf('Blue  H=%.4f V=%.4f D=%.4f Entropy=%.4f\n', resB2.H(1,2), resB2.V(1,2), resB2.D(1,2), resB2.Entropy);