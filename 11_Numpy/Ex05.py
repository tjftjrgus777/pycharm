import numpy as np
count = 5
su = 2

result = np.repeat(su, count)
print('result:',result)
print(type(result))

arr1 = np.array([1,2])
arr2 = np.array([3,4])
print(arr1+arr2)

result = np.concatenate((arr1,arr2)) # 하나의 배열만 넘겨줘야 함
print('result:',result)

hs = np.hstack((arr1,arr2))
print('hs:',hs)

vs = np.vstack((arr1,arr2))
print('vs:',vs)

ravel = vs.ravel()
print('ravel:',ravel)