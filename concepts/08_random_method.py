import numpy as np

rng = np.random.default_rng()
rng2 = np.random.default_rng(seed=1) # If seed is 1 then you'll get the same numbers again and again

print(rng.integers(low=1, high=7)) # dice exclusive of high value

print(rng.integers(low=1, high=21, size=3))
print(rng.integers(low=1, high=21, size=(3, 2)))


# float point numbers

# np.random.seed(seed=1)
print(np.random.uniform(low=-1, high=1, size=(3, 2)))


array = np.array([1, 2, 3, 4, 5])
rng.shuffle(array)
print(array)


fruits = np.array(['🍎', '🍌', '🍉', '🍊', '🍍'])
print(fruits)
fruit = rng.choice(fruits)
fruits = rng.choice(fruits, size=(3, 3))
print(fruit)
print(fruits)