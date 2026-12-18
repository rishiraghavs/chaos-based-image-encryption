clc;
clear all;
close all;
image=imread("E:\MINI\original_img.png");
    a1 = image(:,:,1);
    a2 = image(:,:,2);
    a3 = image(:,:,3);

% % %%%%%%%% for rgb images %%%%%%%%%%%%%%
% % %%%%%%%%%%%% for original image %%%%%%%%%%%%

%a1=imread("D:\Papers\Paper_work_Own\IE_GAN_2024\rgb_test_images_original\2_baboon_r.TIF");
figure();
imhist(a1);
[pixelCountR grayLevelsR] = imhist(a1);
bar(pixelCountR, 'r');
xlabel('Pixel Intensity','fontweight','bold','fontsize',14);
ylabel('Number of Pixels','fontweight','bold','fontsize',14);
title('Histogram of Red Plane','fontweight','bold','fontsize',14);
xt = get(gca, 'XTick');
set(gca, 'FontSize', 14,'fontweight','bold');
yt = get(gca, 'YTick');
set(gca, 'FontSize', 14,'fontweight','bold')

%a2=imread("D:\Papers\Paper_work_Own\IE_GAN_2024\rgb_test_images_original\2_baboon_g.TIF");
figure();
imhist(a2);
[pixelCountR grayLevelsR] = imhist(a2);
bar(pixelCountR, 'g');
xlabel('Pixel Intensity','fontweight','bold','fontsize',14);
ylabel('Number of Pixels','fontweight','bold','fontsize',14);
title('Histogram of Green Plane','fontweight','bold','fontsize',14);
xt = get(gca, 'XTick');
set(gca, 'FontSize', 14,'fontweight','bold');
yt = get(gca, 'YTick');
set(gca, 'FontSize', 14,'fontweight','bold') 

%a3=imread("D:\Papers\Paper_work_Own\IE_GAN_2024\rgb_test_images_original\2_baboon_b.TIF");
figure();
imhist(a3);
[pixelCountR grayLevelsR] = imhist(a3);
bar(pixelCountR, 'b');
xlabel('Pixel Intensity','fontweight','bold','fontsize',14);
ylabel('Number of Pixels','fontweight','bold','fontsize',14);
title('Histogram of Blue Plane','fontweight','bold','fontsize',14);
xt = get(gca, 'XTick');
set(gca, 'FontSize', 14,'fontweight','bold');
yt = get(gca, 'YTick');
set(gca, 'FontSize', 14,'fontweight','bold') 

% 
% %%%%%%%%%%%% for encrypted image %%%%%%%%%%%%
% 

imenc=imread("E:\MINI\encrypted_img.png");
    b1 = imenc(:,:,1);
    b2 = imenc(:,:,2);
    b3 = imenc(:,:,3);


%b1=imread("D:\Papers\Paper_work_Own\IE_GAN_2024\rgb_test_images_original\2_baboon_r.TIF");
figure();
imhist(b1);
[pixelCountR grayLevelsR] = imhist(b1);
bar(pixelCountR, 'r');
xlabel('Pixel Intensity','fontweight','bold','fontsize',14);
ylabel('Number of Pixels','fontweight','bold','fontsize',14);
title('Histogram of Red Plane','fontweight','bold','fontsize',14);
xt = get(gca, 'XTick');
set(gca, 'FontSize', 14,'fontweight','bold');
yt = get(gca, 'YTick');
set(gca, 'FontSize', 14,'fontweight','bold')


%b2=imread("D:\Papers\Paper_work_Own\IE_GAN_2024\rgb_test_images_original\2_baboon_g.TIF");
figure();
imhist(b2);
[pixelCountR grayLevelsR] = imhist(b2);
bar(pixelCountR, 'g');
xlabel('Pixel Intensity','fontweight','bold','fontsize',14);
ylabel('Number of Pixels','fontweight','bold','fontsize',14);
title('Histogram of Green Plane','fontweight','bold','fontsize',14);
xt = get(gca, 'XTick');
set(gca, 'FontSize', 14,'fontweight','bold');
yt = get(gca, 'YTick');
set(gca, 'FontSize', 14,'fontweight','bold') 

%b3=imread("D:\Papers\Paper_work_Own\IE_GAN_2024\rgb_test_images_original\2_baboon_b.TIF");
figure();
imhist(b3);
[pixelCountR grayLevelsR] = imhist(b3);
bar(pixelCountR, 'b');
xlabel('Pixel Intensity','fontweight','bold','fontsize',14);
ylabel('Number of Pixels','fontweight','bold','fontsize',14);
title('Histogram of Blue Plane','fontweight','bold','fontsize',14);
xt = get(gca, 'XTick');
set(gca, 'FontSize', 14,'fontweight','bold');
yt = get(gca, 'YTick');
set(gca, 'FontSize', 14,'fontweight','bold') 
