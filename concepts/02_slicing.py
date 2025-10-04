import numpy as np

array = np.array([[1, 2, 3, 4], 
                  [5, 6, 7, 8], 
                  [9, 10, 11, 12], 
                  [13, 14, 15, 16]])

print(array[1::2], '\n')

print(array[:, 0], '\n') # selects first column from every row

print(array[:2, :2], '\n') # selects first quadrant

print(array[:2, 2:], '\n') # selects second quadrant

print(array[2:, :2], '\n') # selects third quadrant

print(array[2:, 2:], '\n') # selects fourth quadrant

# similarly you can do for higher dimensional arrays. Similar to python slicing, can use steps, can use -1 for last element reference.