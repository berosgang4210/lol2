import numpy as np
import matplotlib.pyplot as plt
import cv2

path = r"bird.jpg"
img = cv2.imread(path, 1)

plt.subplot(1, 4, 1)
plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
plt.title("Original RGB")

blue, green, red = cv2.split(img)

plt.subplot(1, 4, 2)
plt.imshow(blue, cmap="gray")
plt.title("Blue Channel")

plt.subplot(1, 4, 3)
plt.imshow(green, cmap="gray")
plt.title("Green Channel")

plt.subplot(1, 4, 4)
plt.imshow(red, cmap="gray")
plt.title("Red Channel")

plt.tight_layout()
plt.show()

img_merge = cv2.merge([blue, green, red])
img_rgb = cv2.cvtColor(img_merge, cv2.COLOR_BGR2RGB)
plt.imshow(img_rgb)
plt.title("Blue, Green, Red Channel Merged Image")
plt.show()
