import cv2
img=cv2.imread("photo.png")
if img is None:
    print("Not Found")
    exit()

h,w=img.shape[:2]
print(h,w)



crop=img[0:100,0:200]
print(crop.shape)
cv2.imshow("crop",crop)
cv2.waitKey(0)
cv2.destroyAllWindows()

img2=img.copy()
img2[:,:,2]=0
img2[0:50,0:50]=[0,255,0]
