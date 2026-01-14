import numpy as np

a = range(5)
print('a:',a)
print(type(a))

for i in a:
    print(i, end=' ')
print('\n')

b = np.arange(5)
print('b:',b)
print(type(b))

for i in b:
    print(i, end=' ')
print('\n')

b = np.arange(3,15,4)
print('b:',b)
print(type(b))
print(b.ndim)
print(b.shape)

c = np.arange(2*3).reshape(2,3)
print('c:',c)
print(c.ndim)
print(c.shape)