import cv2 as cv

cap = cv.VideoCapture(0)
# cap = cv.VideoCapture("D:/kuliah JTD/belajar aroc/854745-hd_1280_720_50fps.mp4")

while True:
    ret, frame = cap.read()
    if not ret:
        print("Gagal menangkap frame")
        break

    cv.imshow("Kamera", frame)

    if cv.waitKey(1) & 0xFF == ord('q'):
        break
cap.release()
cv.destroyAllWindows()
