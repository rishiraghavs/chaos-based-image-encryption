function calculate_plane_wise_percentage_rgb(original_image_path, encrypted_image_path)
    % Read the original and encrypted images in RGB
    original_img = imread("E:\IMAGE ENCRYPTION\CHOOSEN_IMG\PEPPER.tiff");
    encrypted_img = imread("E:\IMAGE ENCRYPTION\final_encrypted_img_2Dmap.tif");

    % Check if the images are indeed RGB
    if size(original_img, 3) ~= 3 || size(encrypted_img, 3) ~= 3
        error('One or both of the images are not RGB.');
    end
    
    % Get the size of the images (assuming both images are of the same size)
    [rows, cols, ~] = size(original_img);
    
    % Loop over the 3 color channels: 1=Red, 2=Green, 3=Blue
    channel_names = {'Red', 'Green', 'Blue'};
    
    for ch = 1:3
        % Extract one channel from each image
        orig_channel = original_img(:,:,ch);
        enc_channel  = encrypted_img(:,:,ch);
        
        % Initialize arrays to store percentages
        ones_percentage_original = zeros(1, 8);
        zeros_percentage_original = zeros(1, 8);
        ones_percentage_encrypted = zeros(1, 8);
        zeros_percentage_encrypted = zeros(1, 8);
        
        % Original image bit-plane analysis
        for bit = 1:8
            bit_plane = bitget(orig_channel, bit);
            ones_count = sum(bit_plane(:) == 1);
            zeros_count = sum(bit_plane(:) == 0);
            total_pixels = numel(bit_plane);
            ones_percentage_original(bit) = (ones_count / total_pixels) * 100;
            zeros_percentage_original(bit) = (zeros_count / total_pixels) * 100;
        end
        
        % Encrypted image bit-plane analysis
        for bit = 1:8
            bit_plane = bitget(enc_channel, bit);
            ones_count = sum(bit_plane(:) == 1);
            zeros_count = sum(bit_plane(:) == 0);
            total_pixels = numel(bit_plane);
            ones_percentage_encrypted(bit) = (ones_count / total_pixels) * 100;
            zeros_percentage_encrypted(bit) = (zeros_count / total_pixels) * 100;
        end
        
        % Display results channel-wise
        fprintf('\n===== %s Channel =====\n', channel_names{ch});
        fprintf('Original Image:\n');
        for bit = 1:8
            fprintf('Bit Plane %d: Ones: %.2f%%, Zeros: %.2f%%\n', ...
                bit, ones_percentage_original(bit), zeros_percentage_original(bit));
        end
        
        fprintf('\nEncrypted Image:\n');
        for bit = 1:8
            fprintf('Bit Plane %d: Ones: %.2f%%, Zeros: %.2f%%\n', ...
                bit, ones_percentage_encrypted(bit), zeros_percentage_encrypted(bit));
        end
    end
end

% Example usage:
% calculate_plane_wise_percentage_rgb('original_rgb.png', 'encrypted_rgb.png');
