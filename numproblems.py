import numpy as np
print(np.__version__)

# students marks analysis

import numpy as np

marks = np.array([85, 90, 75, 60, 95])

print("Total:", np.sum(marks))
print("Average:", np.mean(marks))
print("Highest:", np.max(marks))
print("Lowest:", np.min(marks))

passed=marks[marks>=40]
print("Number of students passed:", len(passed))

# temperature analysis

temperatures = np.array([28, 30, 32, 29, 35, 31, 27])

print("Average:", np.mean(temperatures))
print("Highest:", np.max(temperatures))
print("Lowest:", np.min(temperatures))

hotdays=temperatures[temperatures>30]
print("hotdays:",hotdays)

# sales analysis

import numpy as np

sales = np.array([1000, 1500, 2000, 1800, 2500])

print("Total Sales:", np.sum(sales))
print("Average Sales:", np.mean(sales))
print("Highest Sales:", np.max(sales))
print("Lowest Sales:", np.min(sales))

# matrix addition

import numpy as np

a = np.array([
    [10, 20],
    [30, 40]
])

b = np.array([
    [1, 2],
    [3, 4]
])

result = a + b

print("Result:")
print(result)

# count passing students

marks=np.array([35, 45, 67, 89, 92, 28, 76])
passed=marks[marks>=40]
print("Number of students passed:", len(passed))
print("number of failed students:",len(marks[marks<40]))