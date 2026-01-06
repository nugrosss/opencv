import cv2 as cv # Mengimpor pustaka OpenCV dengan alias cv

gambar = cv.imread(r"D:\kuliah JTD\belajar aroc\opencv\image.png") # Membaca gambar dari path yang ditentukan

cv.imshow("Gambar", gambar)# Menampilkan gambar dalam jendela bernama "Gambar"
cv.waitKey(0)# Menunggu hingga ada tombol yang ditekan
cv.destroyAllWindows()# Menutup semua jendela OpenCV yang terbuka
