import cv2 as cv
import numpy as np
import os

#Resizing

img1 = cv.imread("fundus_images/0ac436400db4.png")
resized1 = cv.resize(img1,(224,224))
cv.imshow("Resized Fundus Image", resized1)
cv.waitKey(0)
cv.destroyWindow()

#stacking images with numpy

img1 = cv.imread("fundus_images/0ac436400db4.png")
img2 = cv.imread("fundus_images/0d0a21fd354f.png")

resized1 = cv.resize(img1,(224,224))
resized2 = cv.resize(img2,(224,224))

h_stack = np.hstack((resized1,resized2))
v_stack = np.vstack((resized2, resized1))

cv.imshow("Horizontal Stacked", h_stack)
cv.imshow("Vertical Stacked", v_stack)
cv.waitKey(0)
cv.destroyWindow()

#slide show image

image_list = os.listdir("fundus_images")
print(image_list)

for img in image_list[:10]:
        
        path = "fundus_images"
        img_path = path + '/' + img
        
        image = cv.imread(img_path)
        resized = cv.resize(image,(224,224))
        cv.imshow("SlideShow",resized)
        cv.waitKey(1000)
        cv.destroyAllWindows()
        
#loadig grayscale,bgr,as it is (-1) images

grayscale = cv.imread("fundus_images/0ac436400db4.png",0)
bgr = cv.imread("fundus_images/0ac436400db4.png",1)
original = cv.imread("fundus_images/0ac436400db4.png",-1)

image = [grayscale, bgr, original]

for img in image:
        resize = cv.resize(img,(224,224))
        cv.imshow("Fundus Images",resize)
        cv.waitKey(3000)
        cv.destroyWindow("Fundus Images")