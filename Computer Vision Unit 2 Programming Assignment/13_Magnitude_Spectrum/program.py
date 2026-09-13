import cv2
import numpy as np

img = cv2.imread("13_Magnitude_Spectrum/input.jpeg", 0)

dft = cv2.dft(np.float32(img), flags=cv2.DFT_COMPLEX_OUTPUT)
shifted = np.fft.fftshift(dft)

magnitude = cv2.magnitude(shifted[:, :, 0], shifted[:, :, 1])
magnitude = 20 * np.log(magnitude + 1)

magnitude = cv2.normalize(magnitude, None, 0, 255, cv2.NORM_MINMAX)
magnitude = np.uint8(magnitude)

cv2.imwrite("13_Magnitude_Spectrum/output.png", magnitude)

print("Magnitude spectrum saved")