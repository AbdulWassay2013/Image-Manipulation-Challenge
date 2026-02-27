import cv2
import matplotlib.pyplot as plt
image_rgb = cv2.imread("example (1) (1).jpg")

image = cv2.cvtColor(image_rgb,cv2.COLOR_BGR2RGB)
plt.imshow(image_rgb)
plt.title("RGB Image")
plt.show()

gray_image = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
plt.imshow(gray_image,cmap="gray")
plt.title("RGB Image")
plt.show()

crop_rgb = image[100:300,200:400]
plt.imshow(crop_rgb)
plt.title("Crop Image")
plt.show()