import cv2
import matplotlib.pyplot as plt

img = cv2.imread("04_Histogram/input.jpeg", 0)

plt.hist(img.ravel(), 256, [0, 256])
plt.xlabel("Intensity")
plt.ylabel("Frequency")
plt.savefig("04_Histogram/output.png")
plt.close()

print("Histogram saved")