import cv2
from matplotlib import pyplot as plt

img_color = cv2.imread('image1.jpg', 1)
img_grayscale = cv2.imread('image1.jpg', 0)
img_unchanged = cv2.imread('image1.jpg', -1)

#cv2.imshow('1dsfg', img_color) 
#cv2.waitKey() 

plt.imshow(img_color)
plt.axis("off")
plt.show()

plt.axis("off")
plt.imshow(cv2.cvtColor(img_color, cv2.COLOR_BGR2RGB))
plt.show()

plt.imshow(cv2.cvtColor(img_grayscale, cv2.COLOR_BGR2RGB))
plt.axis("off")
plt.show()

