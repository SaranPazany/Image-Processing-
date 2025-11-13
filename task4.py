import cv2
import numpy as np

img_bgr = cv2.imread("lab1.jpg")         
img = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)  

R = img[:, :, 0]
G = img[:, :, 1]
B = img[:, :, 2]

gray = (0.299 * R + 0.587 * G + 0.114 * B).astype(np.uint8)

def manual_threshold(gray_img, thresh=127):
    height, width = gray_img.shape
    binary = np.zeros((height, width), dtype=np.uint8)
    
    for i in range(height):
        for j in range(width):
            if gray_img[i, j] >= thresh:
                binary[i, j] = 255
            else:
                binary[i, j] = 0
    return binary

binary_img = manual_threshold(gray, thresh=127)

cv2.imshow("Original Image", cv2.cvtColor(img, cv2.COLOR_RGB2BGR))
cv2.imshow("Grayscale", gray)
cv2.imshow("Binary (Manual Threshold)", binary_img)

cv2.imwrite("grayscale_manual.png", gray)
cv2.imwrite("binary_manual.png", binary_img)

cv2.waitKey(0)
cv2.destroyAllWindows()