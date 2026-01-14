a=1
b=2
c=3
d=4
print(a)
print(b)
print(c)
print(type(a))
print(type)

# 리스트는 변경 가능

L = [10,20,30,40,50,60,70,80,90]
print('L',L)
L[1] = 22
print('L',L)

print(type(L))
print(len(L))
print(L.__len__())
print(L[0],L[-4])
print(L[1])
print(L[2])
print(L[3])
# print(L[4])
print('L[-1]',L[-1])
print()

total = 0
for i in range(0,len(L),1):
    print(i,L[i])
    total += L[i]
print()
print('total',total)

total = 0
for i in L:
    print(i)
    total += i
print('total',total)

print(L[1:5])
print(L[1:2])
print(L[5:1])
print(L[3:]) # L[3:len(L)]
print(L[:3]) # L[0:3]
print(L[3:-2])
print(L[:])
print(L+L)
print(L * 2)
print(L[2])
print(L[:2])
print(L[2::2])
print(L[::-1])

print(20 in L)
print(27 in L)

L1 = [1,2,3]
L2 = [4,5,6]

for i in zip(L1,L2):
    print(i)

for i,j in zip(L1,L2):
    print(i,j)

# L = [10,20,30,40,50,60,70,80,90]