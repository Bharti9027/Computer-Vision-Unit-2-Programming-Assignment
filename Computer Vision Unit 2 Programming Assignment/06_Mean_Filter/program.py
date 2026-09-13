import cv2

img = cv2.imread("06_Mean_Filter/input.jpeg")

result = cv2.blur(img, (7, 7))

cv2.imwrite("06_Mean_Filter/output.png", result)

print("Mean filtering done")