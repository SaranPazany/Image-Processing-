import cv2
import numpy as np

# Load grayscale image
img = cv2.imread('Image1.jpg', cv2.IMREAD_GRAYSCALE)
img = cv2.resize(img, (256, 256))

# Create mask
M = np.zeros_like(img)
M[50:150, 50:150] = 1

# Apply mask
R = img * M

# Save results
cv2.imwrite('mask.png', M * 255)
cv2.imwrite('masked_result.png', R)

# Display
cv2.imshow('Original', img)
cv2.imshow('Mask', M * 255)
cv2.imshow('Masked Result', R)
cv2.waitKey(0)
cv2.destroyAllWindows()