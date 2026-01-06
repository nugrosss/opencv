import cv2 as cv

# cap = cv.VideoCapture(0)
cap = cv.VideoCapture("WIN_20251217_22_26_58_Pro.mp4")

y_a = 200
y_b = 400

kotak_tinggi = 100
speed = 5
arah = 1


while True:
    ret, frame = cap.read()
    if not ret:
        print("Gagal menangkap frame")
        break

    frame = cv.resize(frame, (650, 480))

    
    
    y1 =200
    y2= 400

    x1= y_a + kotak_tinggi 
    x2= y_b + kotak_tinggi

    frame = cv.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

    kotak_tinggi += speed*arah
    if kotak_tinggi >= 300 or kotak_tinggi <= -250:
        arah *= -1

    print(kotak_tinggi)
    

    


    cv.imshow("Kamera", frame)

    if cv.waitKey(1) & 0xFF == ord('q'):
        break
cap.release()
cv.destroyAllWindows()
