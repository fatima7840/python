#conditional operations where()
import numpy as np
marks=np.array([85, 40, 60, 90, 23])
result=np.where(marks>=40, "pass","fail")
print(result)

# select()
marks=np.array([90, 40, 50, 85,28])
conditions=[
    marks>=90,
    marks>=70,
    marks>=40
]
choices=[
    "A",
    "B",
    "C"
]
result=np.select(conditions, choices, default="fail")
print(result)

# clip
numbers=np.array([8, 14, 25, 38, 50])
result=np.clip(numbers, 10, 40)
print(result)

numbers=np.array([8, 14, 25, 38, 50])
result=np.clip(numbers, 20, 60)
print(result)

# creating an array with missing values
data=np.array([10,20, 40, np.nan, 50])
print(data)

# isnan
data=np.array([10, 40, np.nan, 50, np.nan, 40])
print(np.isnan(data))

# nanmean()
data=np.array([10, 40, np.nan, 50, np.nan, 40])
result=np.nanmean(data)
print(result)

# nanmedian
data=np.array([10, 40, np.nan, 50, np.nan, 40])
result=np.nanmedian(data)
print(result)

# nan_to_num
data=np.array([10, np.nan, 30, np.inf, -np.inf])
result=np.nan_to_num(
    data,
    nan=0,
    posinf=100,
    neginf=-60
    
)
print(result)

# mathematical functions
numbers=np.array([64, 4, 25, 49, 9])
print(np.sqrt(numbers))
print(np.square(numbers))
print(np.power(numbers,2))

# absolute values()
numbers=np.array([10, -13, -40, 80, -3])
result=np.abs(numbers)
print(result)

# exponential functions
numbers=np.array([ 3, 10, 20, 15])
result=np.exp(numbers)
print(result)

# logarithmic functions
numbers=np.array([1, np.e, np.e**2])
result=np.log(numbers)
print(result)

numbers=np.array([10, 20, 80, 100, 400])
result=np.log10(numbers)
print(result)

# trignometric functions
angles=np.array([ 30, 45, 60, 75, 90])
radians=np.deg2rad(angles)
print(radians)
print(np.sin(radians))
print(np.cos(radians))
print(np.tan(radians))

# rounding functions
numbers=np.array([1.234, 2.56, 3.09, 7.89])
print(np.round(numbers,2))
print(np.floor(numbers))
print(np.ceil(numbers))
