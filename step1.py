import cv2
img = cv2.imread(r"E:\AI Engineering TDI\Opencv\photo.png")
print(type(img))
if img is None:
    print("ছবি পাওয়া যায়নি, নাম আর ফোল্ডার দেখো")
# import cv2
# import os
# folder =os.path.dirname(__file__)
# path=os.path.join(folder,"photo.png")
# img=cv2.imread(path)
# print(type(img))

if img is None:
    print("ছবি পাওয়া যায়নি")
else:
    print(img.shape)
    print(img.dtype)
    print(img[0, 0])
    cv2.imshow("my photo", img)
    cv2.waitKey(2000)
    cv2.destroyAllWindows()

#     gray = cv2.imread("photo.jpg", 0)
# print(gray.shape)    # (480, 640), চ্যানেল নেই

# cv2.imwrite("gray_photo.jpg", gray)
