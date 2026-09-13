import cv2

img = cv2.imread("09_Filter_Comparison/input.jpeg")

mean = cv2.blur(img, (7, 7))
gaussian = cv2.GaussianBlur(img, (7, 7), 0)
median = cv2.medianBlur(img, 5)

cv2.imwrite("09_Filter_Comparison/output_mean.png", mean)
cv2.imwrite("09_Filter_Comparison/output_gaussian.png", gaussian)
cv2.imwrite("09_Filter_Comparison/output_median.png", median)

print("All three filters applied")