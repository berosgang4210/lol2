import numpy as np

a = np.array([1, 2, 3, 4, 5, 6, 7, 8])
print("1D array:", a)
print("slicing of 1D array:", a[4])

a2 = np.array([[1, 2, 3, 4, 5, 6, 7, 8],
               [11, 12, 13, 14, 15, 16, 17, 18],
               [21, 22, 23, 24, 25, 26, 27, 28],
               [31, 32, 33, 34, 35, 36, 37, 38]])
print("2D array:", a2)
print("slicing of 2D array:", a2[2])

a3 = np.array([1, 2, 3, 4, 5, 6, 7, 8])
print(a3[0])
print(a3[1])
print(a3[2])
print(a3[3])

a4 = np.array([12, 223, 45, 68, 5, 6, 7, 8])
print(a4[::])

print(a2[1:])
print(a2[:, 1:4])
print(a2[1:4, 1:4])
print(a2[1, 3])
