import cv2
import numpy as np

img = cv2.imread("03_Contrast_Stretching/input.jpg", 0)

minimum = np.min(img)
maximum = np.max(img)

stretched = ((img.astype(float)-minimum) * 255/(maximum-minimum)).astype(np.uint8)

cv2.imwrite("03_Contrast_Stretching/output.png", stretched)

print("Minimum:", minimum)
print("Maximum:", maximum)