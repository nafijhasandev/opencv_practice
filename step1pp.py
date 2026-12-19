import cv2
import numpy as np

flat = np.full((100, 100), 255, dtype=np.uint8)
cv2.imshow("flat gray", flat)
cv2.waitKey(0)
cv2.destroyAllWindows()