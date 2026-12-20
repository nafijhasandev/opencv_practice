# import cv2
# d=cv2.imread("photo.png")
# print(type(d))
# cv2.imshow("my photo",d)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

import cv2

img=cv2.imread("photo.png",0)
img1=cv2.imread("photo.png",1)

if img is None or img1 is None:
    print("Not Found")
    exit()

print(type(img))

cv2.imshow("my photo",img)
cv2.waitKey(0)
cv2.destroyAllWindows()

cv2.imwrite("out.png",img)

print(img.shape)

print(type(img1))

cv2.imshow("my photo",img1)
cv2.waitKey(0)
cv2.destroyAllWindows()

cv2.imwrite("out1.png",img1)

print(img1.shape)

