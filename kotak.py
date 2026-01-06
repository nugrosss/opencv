import cv2 as cv 

gambar = cv.imread("D:/kuliah JTD/belajar aroc/opencv/image.png")

gambar = cv.resize(gambar, (800, 600))
gambar = cv.rotate(gambar, cv.ROTATE_90_CLOCKWISE)
gambar = cv.circle(gambar, (400, 300), 100, (255, 0, 0), 5)
gambar = cv.putText(gambar, "Halo OpenCV", (250, 550), 
                    cv.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
gambar = cv.rectangle(gambar, (50, 50), (200, 200), (0, 0, 255), 3)
cv.imshow("Gambar", gambar)
cv.waitKey(0)
cv.destroyAllWindows()