t1 = ()
t2 = (1,2,3)
t3 = 1,2,3
t4 = (1,)
t5 = 1,
t6 = (1)
t7 = 1

print(t1, type(t1))
print(t2, type(t2))
print(t3, type(t3))
print(t4, type(t4))
print(t5, type(t5))
print(t6, type(t6))
print(t7, type(t7))

print(len(t1))
print(len(t2))
print(t2[0])
# print(t6[0])

# t2[0] = 100 # tuple은 변경 불가
print(t2)

L = list(t2)
print(L, type(L))
L[0] =100
print(L)
t2 = tuple(L)
print(t2)

x=1
y=2

y,x = x,y
print(x,y)

t = (1,2,3),('a','b')
print(t)
print(t[0])
print(t[0][1])

t = (1,2,3) + ('a','b')
print(t)

t = 1,2,3
print(t[1])

x,y,z = 1,2,3
print(x,y,z)

print("da")
t = (1,2,3,4,5,6,7,8,9,10)
print(t[3:5])
print(t[3:])
print(t[::3])
print(3 in t)

for i in t:
    print(i,end=" ")
print()
for i in range(0, len(t)):
    print(t[i],end=" ")
