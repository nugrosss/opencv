import numpy as np
import cv2 as cv

img = cv.imread(
    "D:/kuliah JTD/belajar aroc/opencv/Screenshot 2026-01-06 083950.png")



hsv = cv.cvtColor(img, cv.COLOR_BGR2HSV)
# gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
# rgb = cv.cvtColor(img, cv.COLOR_BGR2RGB)
# lab = cv.cvtColor(img, cv.COLOR_BGR2Lab)

cv.imshow("BGR", img)
cv.imshow("HSV", hsv)
# cv.imshow("GRAY", gray)
# cv.imshow("RGB", rgb)
# cv.imshow("LAB", lab)
cv.waitKey(0)
cv.destroyAllWindows()