import numpy as np

radii = np.array([1, 2, 3])
array = np.array([1.01, 2.5, 3.99])

print(np.sqrt(radii))
print(np.round(array))
print(np.floor(array))
print(np.ceil(array))
print(np.pi)

areas = np.pi * (radii ** 2)

print(areas)


# Element-wise Arithmetic

array1 = np.array([1, 2, 3])
array2 = np.array([4, 5, 6])

# won't work with different shapes

print(array1 + array2)
print(array1 - array2)
print(array1 * array2)
print(array1 / array2)
print(array1 ** array2)


# Comparison operators

scores = np.array([91, 55, 100, 73, 82, 64])

print(scores == 100)
print(scores >= 60)

scores[scores < 60] = 0 # any score less than 60 is being assigned 0
print(scores)