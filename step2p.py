import cv2
img=cv2.imread("image.png")
print(type(img))
if img is None:
    print("Not Found")
    exit()
    h,w=img.shape[:2]
    print(h,w)
cv2.imshow("onu",img)
cv2.waitKey(0)
cv2.destroyAllWindows()
