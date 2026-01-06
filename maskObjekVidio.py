import cv2 as cv
import numpy as np


cap = cv.VideoCapture("WIN_20251217_22_26_58_Pro.mp4")


while True:
    ret, frame = cap.read()
    if not ret:
        print("Gagal menangkap frame")
        break

    frame = cv.resize(frame, (650, 480))

    hsv = cv.cvtColor(frame, cv.COLOR_BGR2HSV)


    lower = np.array([10, 80, 50]) #ubah pada bagian ini untuk membuat contur lebih baik 
    upper = np.array([25, 255, 255])# ini juga ubah untuk membuat contur lebih baik

    mask = cv.inRange(hsv, lower, upper)


    cv.imshow("Kamera", frame)
    cv.imshow("Mask", hsv)
    cv.imshow("Result", mask)
    
    if cv.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv.destroyAllWindows()