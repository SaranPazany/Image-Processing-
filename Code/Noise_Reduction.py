import cv2
import numpy as np

# Load image
img = cv2.imread('Image1.jpg', cv2.IMREAD_GRAYSCALE)
img = cv2.resize(img, (256, 256))

noisy_images = []
for i in range(10):
    noise = np.random.normal(0, 20, img.shape)
    noisy = img + noise
    noisy = np.clip(noisy, 0, 255)
    noisy_images.append(noisy)

# Average the noisy images
avg_img = np.mean(noisy_images, axis=0)
avg_img = np.clip(avg_img, 0, 255).astype(np.uint8)

# Save results
cv2.imwrite('noise_reduced.png', avg_img)

# Display
cv2.imshow('Original', img)
cv2.imshow('Averaged Noise Reduction', avg_img)
cv2.waitKey(0)
cv2.destroyAllWindows()