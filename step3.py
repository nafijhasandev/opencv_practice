import cv2
img = cv2.imread("image.png")
if img is None:
    print("Not Found")
    exit()

print(img.shape)                         # (476, 275, 3)

# resize: মাপ ঠিক করে দেওয়া
small = cv2.resize(img, (138, 238))      # (width, height) ক্রমে
print(small.shape)                       # (238, 138, 3)

# resize: গুণ করে
half = cv2.resize(img, None, fx=0.5, fy=0.5)
print(half.shape)                        # (238, 138, 3)

# flip
mirror = cv2.flip(img, 1)                # বাঁ-ডান উল্টো (আয়নার মতো)
upside = cv2.flip(img, 0)                # ওপর-নিচ উল্টো
both   = cv2.flip(img, -1)               # দুটোই

# rotate
r = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
print(r.shape)                           # (275, 476, 3)