import cv2 as cv
import numpy as np

img = cv.imread(
    "D:/kuliah JTD/belajar aroc/" 
    "opencv/Screenshot 2026-01-06 083950.png"
    )
hsv = cv.cvtColor(img, cv.COLOR_BGR2HSV)


lower = np.array([10, 80, 50])
upper = np.array([25, 255, 255])

mask = cv.inRange(hsv, lower, upper)
result = cv.bitwise_and(img, img, mask=mask)

cv.imshow("Original", img)
cv.imshow("Mask", mask)
cv.imshow("Result", result)
cv.imshow("HSV", hsv)
cv.waitKey(0)
cv.destroyAllWindows()
