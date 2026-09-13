import cv2
import matplotlib.pyplot as plt

img = cv2.imread("05_Histogram_Equalization/input.jpeg", 0)
equalized = cv2.equalizeHist(img)

cv2.imwrite("05_Histogram_Equalization/output.png", equalized)

plt.hist(img.ravel(), 256, [0, 256], alpha=0.5)
plt.hist(equalized.ravel(), 256, [0, 256], alpha=0.5)
plt.savefig("histogram_comparison.png")
plt.close()

print("Histogram equalization done")