import cv2

# img=cv2.imread("photo.png")
# print(type(img))
# if img is None:
#     print("not found")

# print(img.shape)
# print(img.dtype)
# print(img.size)

# print(img[0,0])

# cv2.imshow("my photo",img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# print("এখন অন্য কাজ চলছে...")
# input("Enter চাপো")
gray=cv2.imread("photo.png",0)
print(gray.shape)
import cv2

for flag in [1, 0, -1, 128]:
    img = cv2.imread("photo.png", flag)
    print(flag, "→", img.shape)
cv2.imshow("my photo",gray)
cv2.waitKey(0)
cv2.destroyAllWindows()