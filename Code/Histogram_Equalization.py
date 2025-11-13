import cv2
import numpy as np

# Load grayscale image
img = cv2.imread('Image1.jpg', cv2.IMREAD_GRAYSCALE)
img = cv2.resize(img, (256, 256))

# Step 1: Compute histogram
hist = np.zeros(256, dtype=int)
for value in img.ravel():
    hist[value] += 1

# Step 2: Normalize histogram
hist_norm = hist / hist.sum()

# Step 3: Compute CDF
cdf = np.cumsum(hist_norm)

# Step 4: Equalization
equalized_img = (cdf[img] * 255).astype(np.uint8)

# Step 5: Equalized histogram
eq_hist = np.zeros(256, dtype=int)
for value in equalized_img.ravel():
    eq_hist[value] += 1

# Step 6: Draw histograms manually
def draw_histogram(hist, name="Histogram"):
    hist = hist.astype(np.float32)
    hist_img = np.zeros((300, 256, 1), dtype=np.uint8)
    hist_norm = cv2.normalize(hist, None, 0, 300, cv2.NORM_MINMAX)

    for x in range(256):
        cv2.line(hist_img, (x, 300), (x, 300 - int(hist_norm[x])), 255, 1)

    return hist_img

hist_img = draw_histogram(hist, "Original Histogram")
eq_hist_img = draw_histogram(eq_hist, "Equalized Histogram")

# Save results
cv2.imwrite('equalized_image.png', equalized_img)
cv2.imwrite('original_histogram.png', hist_img)
cv2.imwrite('equalized_histogram.png', eq_hist_img)

# Step 7: Display results
cv2.imshow("Original Image", img)
cv2.imshow("Equalized Image", equalized_img)
cv2.imshow("Original Histogram", hist_img)
cv2.imshow("Equalized Histogram", eq_hist_img)
cv2.waitKey(0)
cv2.destroyAllWindows()
