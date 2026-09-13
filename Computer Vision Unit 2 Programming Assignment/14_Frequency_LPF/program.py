import cv2
import numpy as np

img = cv2.imread("14_Frequency_LPF/input.jpeg", 0)

dft = cv2.dft(np.float32(img), flags=cv2.DFT_COMPLEX_OUTPUT)
shifted = np.fft.fftshift(dft)

rows, cols = img.shape
crow, ccol = rows // 2, cols // 2

mask = np.zeros((rows, cols, 2), np.uint8)
mask[crow-30:crow+30, ccol-30:ccol+30] = 1

filtered = shifted * mask
inverse_shift = np.fft.ifftshift(filtered)

result = cv2.idft(inverse_shift)
result = cv2.magnitude(result[:, :, 0], result[:, :, 1])

result = cv2.normalize(result, None, 0, 255, cv2.NORM_MINMAX)
result = np.uint8(result)

cv2.imwrite("14_Frequency_LPF/output.png", result)

print("Low-pass filtering done")