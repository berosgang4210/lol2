import cv2
import matplotlib.pyplot as plt

img1 = cv2.imread("bird.jpg", 1)
img2 = cv2.imread("apple.jpg", 1)
img2_resized = cv2.resize(img2, img1.shape[1::-1])

added = cv2.add(img1, img2_resized)
subtracted = cv2.subtract(img1, img2_resized)
multiplied = cv2.multiply(img1, 2)
divided = cv2.multiply(cv2.divide(img1, img2_resized), 100)

arith_titles = ["Addition", "Subtraction", "Multiplication", "Division"]
arith_images = [added, subtracted, multiplied, divided]

plt.figure(figsize=(10, 8))
for i in range(4):
    plt.subplot(2, 2, i + 1)
    plt.imshow(cv2.cvtColor(arith_images[i], cv2.COLOR_BGR2RGB))
    plt.title(arith_titles[i])
    plt.axis("off")
plt.tight_layout()
plt.show()

target_size = (800, 800)
img1_bit = cv2.resize(img1, target_size)
img2_bit = cv2.resize(img2, target_size)

img_and = cv2.bitwise_and(img1_bit, img2_bit)
img_or = cv2.bitwise_or(img1_bit, img2_bit)
img_xor = cv2.bitwise_xor(img1_bit, img2_bit)
img_not = cv2.bitwise_not(img1)

bit_titles = ["Bitwise AND", "Bitwise OR", "Bitwise XOR", "Bitwise NOT"]
bit_images = [img_and, img_or, img_xor, img_not]

plt.figure(figsize=(10, 8))
for i in range(4):
    plt.subplot(2, 2, i + 1)
    plt.imshow(cv2.cvtColor(bit_images[i], cv2.COLOR_BGR2RGB))
    plt.title(bit_titles[i])
    plt.axis("off")
plt.tight_layout()
plt.show()
