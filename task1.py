import numpy as np
import cv2

height = 500
width = 300

red_color = (0, 0, 255)
green_color = (0, 255, 0)
blue_color = (255, 0, 0)

red_image = np.full((height, width, 3), red_color, dtype=np.uint8)
green_image = np.full((height, width, 3), green_color, dtype=np.uint8)
blue_image = np.full((height, width, 3), blue_color, dtype=np.uint8)

cv2.imwrite("red_image.png", red_image)
cv2.imwrite("green_image.png", green_image)
cv2.imwrite("blue_image.png", blue_image)

cv2.imshow('Red Image', red_image)
cv2.imshow('Green Image', green_image)
cv2.imshow('Blue Image', blue_image)

cv2.waitKey(0)
cv2.destroyAllWindows()