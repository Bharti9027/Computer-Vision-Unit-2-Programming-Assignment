import cv2

img = cv2.imread("08_Median_Filter/input.jpeg")

result = cv2.medianBlur(img, 5)

cv2.imwrite("08_Median_Filter/output.png", result)

print("Median filtering done")