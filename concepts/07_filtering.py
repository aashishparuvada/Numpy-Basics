import numpy as np

# filter elemets by condition

ages = np.array([[21, 17, 19, 20, 16, 30, 18, 65], 
                 [39, 22, 15, 99 ,18, 19, 20, 21]])

teenagers = ages[ages < 18]
adults = ages[(ages >= 18) & (ages < 65)]
seniors = ages[ages >= 65]
evens = ages[ages % 2 == 0]
odds = ages[ages % 2 != 0]

print(ages)
print(teenagers)
print(adults)
print(seniors)
print(evens)
print(odds)


# Where Function (preserves the shape of original numpy array unlike earlier filtering)

adults = np.where(ages >= 18, ages, np.nan)
print(adults)