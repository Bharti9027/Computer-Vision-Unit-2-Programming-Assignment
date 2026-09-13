import cv2

img = cv2.imread("02_Brightness/input.jpg")

brightness = 50
bright_img = cv2.convertScaleAbs(img, alpha=1.0, beta=brightness)

cv2.imwrite("02_Brightness/output.png", bright_img)

print("Brightness adjusted image saved successfully.")