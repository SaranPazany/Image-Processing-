import cv2
import numpy as np

# Load two grayscale images of same size
A = cv2.imread('Image1.jpg', cv2.IMREAD_GRAYSCALE)
B = cv2.imread('Image2.png', cv2.IMREAD_GRAYSCALE)

# Ensure both are same size
A = cv2.resize(A, (256, 256))
B = cv2.resize(B, (256, 256))

epsilon = 1e-5  # to avoid division by zero

# Arithmetic operations
add = np.clip(A + B, 100, 255).astype(np.uint8)
sub = np.clip(A - B, 0, 255).astype(np.uint8)
mul = np.clip(A * B / 255.0, 0, 255).astype(np.uint8)
div = np.clip(A / (B + epsilon) * 255.0, 0, 255).astype(np.uint8)

# Save results
cv2.imwrite('addition.png', add)
cv2.imwrite('subtraction.png', sub)
cv2.imwrite('multiplication.png', mul)
cv2.imwrite('division.png', div)

# Display
cv2.imshow('Addition', add)
cv2.imshow('Subtraction', sub)
cv2.imshow('Multiplication', mul)
cv2.imshow('Division', div)
cv2.waitKey(0)
cv2.destroyAllWindows()
