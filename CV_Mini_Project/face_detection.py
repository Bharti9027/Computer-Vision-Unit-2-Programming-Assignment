import cv2

img = cv2.imread("input_2.jpg")

if img is None:
    raise SystemExit("Cannot open input_2.jpg")

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
detector = cv2.CascadeClassifier(path)

faces = detector.detectMultiScale(
    gray, 1.1, 5)


for (x, y, w, h) in faces:
    cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 3)

print("Faces detected:", len(faces))

cv2.imwrite("output_2.jpg", img)

cv2.imshow("Face Detection", img)
cv2.waitKey(0)
cv2.destroyAllWindows()