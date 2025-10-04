import numpy as np

# Aggregate functions = summarize data and typically return a single value

array = np.array([[1, 2, 3, 4, 5], 
                  [6, 7, 8, 9, 10]])

print(np.sum(array)) # sum of all elements
print(np.mean(array)) # mean of all elements
print(np.median(array)) # median of all elements
print(np.std(array)) # standard deviation
print(np.var(array)) # variance
print(np.min(array)) # minimum value element
print(np.max(array)) # maximum value element
print(np.argmin(array)) # index of minimum value
print(np.argmax(array)) # index of maximum value

print(np.sum(array, axis=0)) # column wise sum
print(np.sum(array, axis=1)) # row wise sum