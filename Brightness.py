import cv2
import matplotlib.pyplot as plt
import numpy as np
image = cv2.imread("example (1) (1).jpg")

image_rgb = cv2.cvtColor(image,cv2.COLOR_BGR2RGB)
(h,w) = image.shape[:2]
center = (w // 2,h // 2)
m = cv2.getRotationMatrix2D(center,45,1.0)
rotation = cv2.warpAffine(image,m,(w,h))
rotation = cv2.cvtColor(rotation,cv2.COLOR_BGR2RGB)
plt.imshow(rotation)
plt.show()

brightness = np.ones(image.shape,dtype="uint8") * 60
brighter = cv2.add(image,brightness)
brighter_rgb = cv2.cvtColor(brighter,cv2.COLOR_BGR2RGB)
plt.imshow(brighter_rgb)
plt.show()