L= [10,20,30]
print(L)

print(L[:])
print(L[0:len(L)])

for i in L:
    print(i, end='')
print()

for i in range(len(L)):
    print(L[i], end='')
print()

i=0
while i<len(L): # 0<3 1<3 2<3
    print(L[i], end='')
    i+=1
print()

print(L)
# L[3:3] = [40]
L.append(40)
L.append(20)
print(L)

L.insert(1,100)
print(L)
L.insert(4,35)
print(L)

print(L.count(20))
# print(L.index(1))
print(L.index(20))
# print(L.remove(30))
L.remove(20)
print(L)

L.reverse()
print(L)
print(L[0])

L.sort() # 오름차순 정렬
print(L)

L.sort(reverse=True) # 내림차순 정렬
print(L)

print('------------')

f = ['blueberry','apple','Grape', 'banana']
print(f)

f.sort()
print(f)

jumsu = [90,25,67,45,80]
print(jumsu)

total = 0
for i in range(0, len(jumsu)):
    total += jumsu[i]
print(total)

total = 0
for i in jumsu:
    total += i
print(total)

# def sum(x):
#     total = 0
#     for i in x:
#         print(i, jumsu[i])
#         total += jumsu[i]
#     return total

print('합계', sum(jumsu))
print('최대:', max(jumsu))
print('최소:', min(jumsu))

L = ['kim 70', 'park 90','hong 80']
print(L)

total = 0
for i in L:
    # print(i)
    one = i.split()
    # print(one)
    total += int(one[1])
print('합계:', total)

L =[]
# 반복해서 숫자 5개 입력받아 리스트에 넣고
# 합계출력
i=0
total =0
while i < 5:
    L.append(input("숫자입력:") )
    i+=1
for i in L:
    total +=int(i)
print(total)