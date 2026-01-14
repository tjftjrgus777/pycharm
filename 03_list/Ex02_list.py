L = ['apple','banana',100,200]
print(L)

# L[1] = 9
L[1:1]= [9]
print(L)

L[4:4] = [150]
print(L)

L[1:2] = [1,2,3]
print(L)

# L[1] = [10,20]
# print(L)
# print(L[1])

del L[4]
print(L)

del L[1:3]
print(L)

del L
# print(L) 위에 리스트 변수 L을 지워서 없는 변수를 호출했기 때문에 에러