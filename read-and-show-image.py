import cv2 as cv

img1 = cv.imread("fundus_images/0ac436400db4.png")
img2 = cv.imread("fundus_images/0d0a21fd354f.png")

cv.imshow("Fundus Image 1", img1)
cv.imshow("Fundus Image 2", img2)

cv.waitKey(0)

cv.destroyWindow()

cv.destroyAllWindows()