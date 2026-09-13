import cv2

img = cv2.imread("07_Gaussian_Filter/input.jpeg")

result = cv2.GaussianBlur(img, (7, 7), 0)

cv2.imwrite("07_Gaussian_Filter/output.png", result)

print("Gaussian filtering done")