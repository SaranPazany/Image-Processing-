import cv2
import numpy as np
import matplotlib.pyplot as plt

# Load grayscale image
img = cv2.imread('../Image/Image1.jpg', cv2.IMREAD_GRAYSCALE)
img = cv2.resize(img, (256, 256))

# Compute histogram
hist = np.zeros(256)
for value in img.ravel():
    hist[value] += 1

# Normalize histogram to probability
hist_norm = hist / hist.sum()

# Compute cumulative distribution function (CDF)
cdf = np.cumsum(hist_norm)

# Equalization formula
equalized_img = (cdf[img] * 255).astype(np.uint8)

# Equalized histogram
eq_hist = np.zeros(256)
for value in equalized_img.ravel():
    eq_hist[value] += 1

# Save equalized image
cv2.imwrite('equalized_image.png', equalized_img)

# Show results
plt.figure(figsize=(10,5))
plt.subplot(2,2,1); plt.title("Original Image"); plt.imshow(img, cmap='gray')
plt.subplot(2,2,2); plt.title("Equalized Image"); plt.imshow(equalized_img, cmap='gray')
plt.subplot(2,2,3); plt.title("Original Histogram"); plt.plot(hist)
plt.subplot(2,2,4); plt.title("Equalized Histogram"); plt.plot(eq_hist)
plt.tight_layout()
plt.savefig('histogram_comparison.png')
plt.show()