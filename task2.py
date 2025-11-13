import numpy as np
import cv2

if __name__ == "__main__":
    H, W = 400, 600
    img = np.zeros((H, W, 3), dtype=np.uint8)

    x0, y0 = 86, 58
    x1, y1 = 286, 208

    rect_color = (0, 255, 0)   
    diag_color = (255, 0, 0)   

    img[y0, x0:x1 + 1] = rect_color       
    img[y1, x0:x1 + 1] = rect_color        
    img[y0:y1 + 1, x0] = rect_color        
    img[y0:y1 + 1, x1] = rect_color        

    for x in range(W):
        y = int((x / (W - 1)) * (H - 1))
        if 0 <= y < H:
            img[y, x] = diag_color

    cv2.imwrite("drawn_image_fixed.png", img)
    cv2.imshow("Result", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
