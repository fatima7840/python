import numpy as np

zeros=np.zeros(5)
print(zeros)

ones=np.ones(6)
print(ones)

values=np.full(3,8)
print(values)

values=np.arange(1,11)
print(values)

values=np.arange(1,11,3)
print(values)

numbers=np.linspace(1,11,4)
print(numbers)

identity=np.eye(2)
print(identity)

# array indexing

numbers=np.array([10, 20, 30, 40])
print(numbers[0])
print(numbers[2])
print(numbers[::-1])
print(numbers[-1])

matrix=np.array([
    [10, 20, 30],
    [40, 50, 60]
])
print(matrix[0,1])
print(matrix[1,2])

# array slicing

numbers=np.array([10, 20, 30, 40, 50, 60])
print(numbers[0:3])
print(numbers[1:4])
print(numbers[:5])
print(numbers[0:5:2])

matrix=np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])
print(matrix[0:3,0:2])
print(matrix[0:1,0:3])

# modifying array elements

numbers=np.array([10, 20,30, 40, 50])
numbers[2]=50
print(numbers)

numbers=np.array([10, 20, 30, 0, 50])
numbers[1:4]=0
print(numbers)

#copying an array

original=np.array([10, 20, 30])
copied=original.copy()
copied[1]=100
print("original:", original)
print("copied:", copied)

# mathematical operations

a=np.array([10, 20, 30])
b=np.array([1,2, 3])
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a**2)

# scalar operations

numbers=np.array([10, 20, 30])
print(numbers+5)
print(numbers*2)
print(numbers/10)

#comparison operators

marks=np.array([45, 65, 85, 35, 90])
print(marks>40)

# logical operators

marks=np.array([45, 65, 85, 35, 90])
result=(marks>=40)&(marks<=85)
print(result)

marks=np.array([45, 65, 85, 35, 90])
result=(marks>=40)| (marks<=85)
print(result)

# numpy aggregation functions

marks=np.array([85, 90, 75, 88, 92])
print("sum:",np.sum(marks))
print("mean:",np.mean(marks))
print("maximum:",np.max(marks))
print("minimum:",np.min(marks))

numbers=np.array([10, 20, 30, 40, 50])
print(np.median(numbers))
print(np.argmin(numbers))
print(np.argmax(numbers))
print(np.unique(numbers))
print(np.sort(numbers))

# reshaping arrays

numbers=np.array([1, 2, 3, 4, 5, 6])
matrix=numbers.reshape(2,3)
print(matrix)

numbers=np.array([1, 2, 3, 4, 5, 6])
matrix=numbers.reshape(3,2)
print(matrix)

numbers=np.array([1, 2, 3, 4, 5, 6])
matrix=numbers.reshape(2,-1)
print(matrix)

matrix=np.array([
    [1, 2, 3],
    [4, 5, 6]
])
flat=matrix.flatten()
print(flat)








