import numpy as np

a = np.array([-1,3,2,-6])
b = np.array([3,6,1,2]) # 배열
c = np.array([3,6,1,2])

print(type(a))
print(a.ndim)
print(a.shape)

L1 =[1,2,3]
L2 =[4,5,6]
print('L1+L2:',L1+L2)
# print('L1*L2:',L1*L2)
print('a+b:',a+b)
print('a*b:',a*b)
ab = np.matmul(a,b) # 곱하기 한걸 더하기
print('ab:',ab)
print()

A = a.reshape([2,2])
print('A:',A)
print(A.ndim)
print(A.shape)
print()

B = np.reshape(b,[2,2])
print('B:',B)
print(B.ndim)
print(B.shape)

print('A+B:\n',A+B)

AB = np.matmul(A,B)
print('AB:\n',AB)
# A           B
# [[a b]      [[e f]
# [c d]]      g h]]
# [[ae+bg    af+bh]
#  [ce+dg    cf+dh]]


AA = np.reshape(A,[1,4])
print('AA:\n',AA)
print(AA.ndim)
print(AA.shape)

BB = np.reshape(B,[4]) # [4] 괄호 해도 되고 안해도 됨
print('BB:\n',BB)
print(BB.ndim)
print(BB.shape)

print('A:\n',A)
A = np.transpose(A) # 행번호와 열번호를 바꾸는 함수 , 전치
# A = A.T # 왜 위에거랑 같은걸까 변경한걸 다시 변경하는게 아닌가?
print('A:\n',A)