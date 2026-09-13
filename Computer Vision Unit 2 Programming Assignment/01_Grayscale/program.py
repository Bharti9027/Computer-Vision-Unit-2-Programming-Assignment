import cv2

img = cv2.imread("01_Grayscale/input.jpg")

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

cv2.imwrite("01_Grayscale/output.png", gray)

print("Grayscale image saved successfully.")