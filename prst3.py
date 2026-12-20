import cv2
import numpy as np
img=cv2.imread("image.png")
if img is None:
    print("Not Found")
    exit()
print(type(img))
print(img.shape)
cv2.imshow("resize",img)
cv2.waitKey(0)
cv2.destroyAllWindows()

small = cv2.resize(img, (200, 100))    
print(small.shape) 

half = cv2.resize(img, None, fx=0.5, fy=0.5)
print(half.shape)  

halfdou = cv2.resize(img, None, fx=2, fy=2)
print(halfdou.shape)  

mirror = cv2.flip(img, 1)              
upside = cv2.flip(img, 0)              
both   = cv2.flip(img, -1)  

r = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
print(r.shape)
a=cv2.flip(img, 1)
b=img[:, ::-1]
print(np.array_equal(a, b))

cv2.imshow("mirror", mirror)
cv2.imshow("upside", upside)
cv2.imshow("both", both)
cv2.waitKey(0)
cv2.destroyAllWindows()