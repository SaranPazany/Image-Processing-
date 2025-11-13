import cv2
import numpy as np

img_bgr = cv2.imread("lab1.jpg")
img = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB) 

H, W, C = img.shape

vertical_flip = np.zeros_like(img)
for y in range(H):
    vertical_flip[y, :, :] = img[H - 1 - y, :, :]

horizontal_flip = np.zeros_like(img)
for x in range(W):
    horizontal_flip[:, x, :] = img[:, W - 1 - x, :]

cv2.imwrite("vertical_flip.png", cv2.cvtColor(vertical_flip, cv2.COLOR_RGB2BGR))
cv2.imwrite("horizontal_flip.png", cv2.cvtColor(horizontal_flip, cv2.COLOR_RGB2BGR))

cv2.imshow("Original", cv2.cvtColor(img, cv2.COLOR_RGB2BGR))
cv2.imshow("Vertical Flip", cv2.cvtColor(vertical_flip, cv2.COLOR_RGB2BGR))
cv2.imshow("Horizontal Flip", cv2.cvtColor(horizontal_flip, cv2.COLOR_RGB2BGR))

cv2.waitKey(0)
cv2.destroyAllWindows()
