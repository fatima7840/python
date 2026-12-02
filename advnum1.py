# split()
import numpy as np
numbers= np.array([10, 20, 30, 40, 50, 60])
result=np.split(numbers,2)
for part in result:
    print(part)
    
# array_split()
numbers=np.array([10, 20, 30, 40, 50])
result=np.array_split(numbers,3) 
for part in result:
    print(part)  
    
# hsplit() and vsplit()
matrix=np.array([
    [1, 2, 3, 4],
    [5, 6, 7, 8]
])     
result=np.hsplit(matrix,2)
for part in result:
    print(part)
    
matrix=np.array([
    [1, 2, 3, 4],
    [5, 6, 7, 8]
])     
result=np.vsplit(matrix,2)
for part in result:
    print(part) 
    
matrix=np.array([
    [[1, 2, 3],
     [4, 5, 6]],
    [[7, 8, 9],
     [0, 9, 7]]
]) 
result=np.vsplit(matrix,2)
for part in result:
    print(part)   
       
# sort()
numbers=np.array([50, 40, 20, 10, 30])
result=np.sort(numbers)
print(result)  

# argsort
numbers=np.array([50, 40, 20, 10, 30])
result=np.argsort(numbers)
print(result)

#unique()
numbers=np.array([10, 20, 40, 10, 50, 20, 20])
result=np.unique(numbers)
print(result)

values, count=np.unique(numbers, return_counts=True)
print(values)
print(count)

# bincount
numbers=np.array([0, 0, 2, 2, 2, 4, 4, 5, 5, 5, 5]) 
result=np.bincount(numbers)
print(result)  

# partition
numbers=np.array([10, 40, 50, 30, 60, 20])
result=np.partition(numbers,3)
print(result)  
           
    
    