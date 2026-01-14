import numpy as np
a = np.array([[1,2],[3,4],[5,6]])
print('a:\n',a)
print(a.ndim)
print()

print(a[0][0],a[1][1],a[2][0])
print([a[0][0],a[1][1],a[2][0]])
print()
print(a[[0,1,2],[0,1,0]])
print(a[0,0])
print(a[0])
print(a[[0]])
print()
result = a > 2
print("result:\n",result)
print(a[result])
print(a[a > 2])
print('------------')

# arr:
# [[1 2 3]
#  [4 5 6]
# [7 8 9]
# [10 11 12]
#  [13 14 15]]

# arr = np.arange(1, 16).reshape(5, 3)
arr = np.array(range(1, 16)).reshape(5, 3)
print('arr:\n',arr)
print()
print('arr:',arr)
print()

# [[4 5]
# [7 8]]
print(arr[1][:2])
print(arr[2][:2])
print(arr[1:3,0:2])
print()

print(arr[:3])
print()

print(arr[:,0:2])
print()

arr1 = np.zeros(3)
print('arr1:',arr1)

arr2 = np.zeros((2,3))
print('arr2:',arr2)

arr3 = np.ones((2,3))
print('arr3:',arr3)

arr4 = np.full((2,3),7)
print('arr4:',arr4)

arr5 = np.eye(3)
print('arr5:\n',arr5)