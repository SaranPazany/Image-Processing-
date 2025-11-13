import cv2
import numpy as np

img_bgr = cv2.imread("lab1.jpg")         
img = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)  

H, W, _ = img.shape

R = np.zeros((H, W, 3), dtype=np.uint8)
G = np.zeros((H, W, 3), dtype=np.uint8)
B = np.zeros((H, W, 3), dtype=np.uint8)

for y in range(H):
    for x in range(W):
        r, g, b = img[y, x]
        R[y, x] = [r, 0, 0]
        G[y, x] = [0, g, 0]
        B[y, x] = [0, 0, b]

cv2.imwrite("red_channel.png", cv2.cvtColor(R, cv2.COLOR_RGB2BGR))
cv2.imwrite("green_channel.png", cv2.cvtColor(G, cv2.COLOR_RGB2BGR))
cv2.imwrite("blue_channel.png", cv2.cvtColor(B, cv2.COLOR_RGB2BGR))

cv2.imshow("Original Image", cv2.cvtColor(img, cv2.COLOR_RGB2BGR))
cv2.imshow("Red Channel", cv2.cvtColor(R, cv2.COLOR_RGB2BGR))
cv2.imshow("Green Channel", cv2.cvtColor(G, cv2.COLOR_RGB2BGR))
cv2.imshow("Blue Channel", cv2.cvtColor(B, cv2.COLOR_RGB2BGR))

cv2.waitKey(0)
cv2.destroyAllWindows()
