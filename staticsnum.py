# mean
import numpy as np
marks=np.array([75, 80, 65, 90, 85, 70, 95])
result=np.mean(marks)
print(result)

# median
marks=np.array([75, 80, 65, 90, 85, 70, 95])
result=np.median(marks)
print(result)

# minimum and maximum
marks=np.array([75, 80, 65, 90, 85, 70, 95])
result=np.max(marks)
print(result)

marks=np.array([75, 80, 65, 90, 85, 70, 95])
result=np.min(marks)
print(result)

# standard deviation
marks=np.array([75, 80, 65, 90, 85, 70, 95])
result=np.std(marks)
print(result)

# variance
marks=np.array([75, 80, 65, 90, 85, 70, 95])
result=np.var(marks)
print(result)

# percentiles
marks=np.array([10, 20, 30, 40, 50, 60, 70, 80])
result=np.percentile(marks,30)
print(result)

marks=np.array([10, 20, 30, 40, 50, 60, 70, 80])
result=np.percentile(marks,45)
print(result)

marks=np.array([10, 20, 30, 40, 50, 60, 70, 80])
result=np.percentile(marks,100)
print(result)

marks=np.array([10, 20, 30, 40, 50, 60, 70, 80])
result=np.percentile(marks,80)
print(result)

# quantiles
marks=np.array([10, 20, 30, 40, 50, 60, 70, 80])
result=np.quantile(marks,[0.20, 0.35, 0.50, 0.10])
print(result)

# correlation
hours=np.array([1, 2, 3, 4, 5])
marks=np.array([40, 50, 60, 70, 80])
result=np.corrcoef(hours, marks)
print(result)

hours=np.array([1, 2, 10, 4, 40])
marks=np.array([40, 50, 60, 70, 80])
result=np.corrcoef(hours, marks)
print(result)

hours=np.array([50, 2, 40, 25, 40])
marks=np.array([60, 50, 60, 80, 70])
result=np.corrcoef(hours, marks)
print(result)

hours=np.array([1, 2,3, 4, 5])
marks=np.array([80, 70, 50, 40, 30])
result=np.corrcoef(hours, marks)
print(result)

# covariance
hours=np.array([1, 2, 3, 4, 5])
marks=np.array([40, 50, 60, 70, 80])
result=np.cov(hours, marks)
print(result)

hours=np.array([1, 2, 3, 4, 5])
marks=np.array([90, 50, 30, 20, 80])
result=np.cov(hours, marks)
print(result)

hours=np.array([1, 4, 3, 6, 5])
marks=np.array([90, 50, 30, 20, 80])
result=np.cov(hours, marks)
print(result)

