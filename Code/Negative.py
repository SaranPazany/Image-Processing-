import cv2
import numpy as np

img = cv2.imread('Image1.jpg')
negative = 255 - img

# Save negative image
cv2.imwrite('negative.png', negative)
cv2.imshow('Original', img)
cv2.imshow('Negative', negative)
cv2.waitKey(0)
cv2.destroyAllWindows()