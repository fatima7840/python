import numpy as np
rng=np.random.default_rng(seed=42)
# creating a random generator
result=rng.integers(1, 10, size=5)
print(result)

# random decimal values
result=rng.random(5)
print(result)

# random sampling
numbers=np.array([10, 20, 30, 40, 50])
result=rng.choice(numbers,size=3, replace=False)
print(result)

numbers=np.array([10, 20, 30, 40, 50])
result=rng.choice(numbers,size=3, replace=True)
print(result)

numbers=np.array([10, 20, 30, 40, 50])
result=rng.choice(numbers,size=4, replace=True)
print(result)

# normal distribution
data=rng.normal(loc=50, scale=10, size=100)
print(np.mean(data))
print(np.std(data))

data=rng.normal(loc=35, scale=5, size=50)
print(np.mean(data))
print(np.std(data))

# uniform distribution
data=rng.uniform(low=20, high=90, size=5)
print(data)
print(np.size(data))

# matrix addition
A=np.array([
    [1, 2],
    [3, 4]
])
B=np.array([
    [5, 6],
    [7, 8]
])
result=A+B
print(result)

# matrix multiplication
A=np.array([
    [1, 2],
    [3, 4]
])
B=np.array([
    [5, 6],
    [7, 8]
])
result=A*B
print(result)

A=np.array([
    [1, 2],
    [3, 4]
])
B=np.array([
    [5, 6],
    [7, 8]
])
result=A@B
print(result)

# dot product
a=np.array([1, 2, 3])
b=np.array([5, 6, 7])
result=np.dot(a,b)
print(result)

# determinant
A=np.array([
    [1, 2],
    [3, 4]
])
result=np.linalg.det(A)
print(result)

A=np.array([
    [5, 2],
    [3, 8]
])
result=np.linalg.det(A)
print(result)

# matrix inverse
A =np.array([
    [5, 7],
    [3, 2]
])
result=np.linalg.inv(A)
print(result)
print(A@result)

# linear equations
A=np.array([
    [5, 8],
    [3, 2]
])
B=np.array([15, 12])
result=np.linalg.solve(A,B)
print(result)

A=np.array([
    [3, 4],
    [1, 2]
])
B=np.array([5, 8])
result=np.linalg.solve(A,B)
print(result)

# eigenvalues and eigenvectors
A=np.array([
    [2, 5],
    [5, 0]
])
values, vectors=np.linalg.eig(A)
print("Eigenvalues:" ,values)
print("Eigenvectors:" ,vectors)
