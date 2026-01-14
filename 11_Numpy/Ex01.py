a = 100
print("a:",a)
print("type(a):",type(a))
print()

arr1 = [1,2,3,4]
print("arr1:",arr1)
print("type(arr1):",type(arr1))
print(len(arr1))
print()

arr2 = [[1,2,3,4],[5,6,7,8]]
print("arr2:",arr2)
print("type(arr2):",type(arr2))
print(len(arr2))
print(len(arr2[0]))
print(len(arr2[1]))
# print(arr2.ndim)
# print(arr2.shape)
print()

import numpy as np # pip install numpy
b = np.array(200)
print("b:",b)
print(type(b))
print(b.ndim) # 차원
print(b.shape)
print()

# c = np.array([1,2,3])
c = np.array([[1,2,3]])
print("c:",c)
print(type(c))
print(c.ndim)
print(c.shape)
print()

c = np.array((1,2,3))
print("c:",c)
print(type(c))
print(c.ndim)
print(c.shape)
print()

d = np.array([[1,2,3,4],[5,6,7,8]])
print("d:",d)
print(type(d))
print(d.ndim)
print(d.shape)
print(d[0][1])
print(d[0])
print(d[0][1:])
print(d[1,2:])
print()

e = np.array([[1,2,3],[4,5,6,7]],dtype=object)
print("e:",e)
print(type(e))
print(e.ndim)
print(e.shape)