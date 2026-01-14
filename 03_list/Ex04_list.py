kor = [70,80,90] # 1차원 리스트
eng = [10,20,30]

L = [[70,80,90],[10,20,30]] # 2차원 리스트, 중첩 리스트, 2행 3열 구조
print(L)
print(len(L))
print(L[0])
print(L[1])
print(L[0][0])
print(L[0][1])
print(L[0][2])
# print(L[0][3])

print(L[1][0])
print(L[1][1])
print(L[1][2])

for i in L:
    print('i',i)
print('----------------')

for i in range(len(L)):
    print('i',i,L[i])
print('----------------')

for L2 in L:
    for L3 in L2:
        print(L3,end=' ')
    print()
print('----------------')

for i in range(len(L)): #L[i]:0행, 1행
    for j in range(0,len(L[i])):
        print(L[i][j],end=' ')
    print()
print('----------------')

data = [[10,20],[30,40],[50,60],[70,80]]

for one in data:
    for two in one:
        print(two,end=' ')
    print()

for i in range(len(data)): # i = 0 1 2 3
    for j in range(0,len(data[i])):
        print(data[i][j],end=' ')
    print()

zero = [i[0] for i in data]
one = [i[-1] for i in data]

zero = [data[i][j] for i in range(len(data)) for j in range(0,len(data[i])) if j == 0]
one = [data[i][j] for i in range(len(data)) for j in range(0,len(data[i])) if j == len(data[i]) - 1]

print(zero)
print(one)
