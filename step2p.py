import cv2
img=cv2.imread("image.png")
print(type(img))
if img is None:
    print("Not Found")
    exit()

h,w=img.shape[:2]
print(h,w)

crop=img[0:100,0:100]
print(crop)

cv2.imshow("onu",crop)
cv2.waitKey(0)
cv2.destroyAllWindows()

cv2.imwrite("crop.png",crop)

print("this is croperd image:",h//4)
print(3*h//4)
print("this is w:",w//4)

print("this is:",3*w//4)
mid=img[h//4:3*h//4,w//4:3*w//4]
print(mid.shape)

img2=img.copy()
img2[:,:,0]=0
right=img[:,w//2:]
print(right.shape)

img3 = img.copy()
img3[0:50, 0:50] = [0, 255, 0]

cv2.imshow("green square", img3)
cv2.waitKey(0)
cv2.destroyAllWindows()

print(img[:, :, ::-1])
import cv2
img=cv2.imread("image.png")
print(type(img))
if img is None:
    print("Not Found")
    exit()

h,w=img.shape[:2]
print(h,w)

crop=img[0:100,0:100]
print(crop)

cv2.imshow("onu",crop)
cv2.waitKey(0)
cv2.destroyAllWindows()

cv2.imwrite("crop.png",crop)

print("this is croperd image:",h//4)
print(3*h//4)
print("this is w:",w//4)

print("this is:",3*w//4)
mid=img[h//4:3*h//4,w//4:3*w//4]
print(mid.shape)

img2=img.copy()
img2[:,:,0]=0
right=img[:,w//2:]
print(right.shape)

img3 = img.copy()
img3[0:50, 0:50] = [0, 255, 0]

cv2.imshow("green square", img3)
cv2.waitKey(0)
cv2.destroyAllWindows()

print(img[:, :, ::-1])

rgb=img[:, :, ::-1].copy()
cv2.imshow("rgb no bgr:",rgb)
cv2.waitKey(0)
cv2.destroyAllWindows()




