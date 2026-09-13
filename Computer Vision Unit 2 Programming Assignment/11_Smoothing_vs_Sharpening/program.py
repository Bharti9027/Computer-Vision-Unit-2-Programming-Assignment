import cv2
import numpy as np

img = cv2.imread("11_Smoothing_vs_Sharpening/input.jpg")

smooth = cv2.GaussianBlur(img, (7, 7), 0)

kernel = np.array([
    [0, -1, 0],
    [-1, 5, -1],
    [0, -1, 0]
])

sharp = cv2.filter2D(img, -1, kernel)

cv2.imwrite("11_Smoothing_vs_Sharpening/output_smooth.png", smooth)
cv2.imwrite("11_Smoothing_vs_Sharpening/output_sharp.png", sharp)

print("Smoothing and sharpening done")