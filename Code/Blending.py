import cv2
import numpy as np

# Load color images
A = cv2.imread('Image1.jpg')
B = cv2.imread('Image2.png')
A = cv2.resize(A, (256, 256))
B = cv2.resize(B, (256, 256))

for alpha in [0.2, 0.5, 0.8]:
    blended = alpha * A + (1 - alpha) * B
    blended = np.clip(blended, 0, 255).astype(np.uint8)
    cv2.imwrite(f'blended_alpha_{alpha}.png', blended)
    cv2.imshow(f'Blended (alpha={alpha})', blended)

cv2.waitKey(0)
cv2.destroyAllWindows()