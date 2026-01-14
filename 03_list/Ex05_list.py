# 1~10 리스트 생성
# L = [1,2,3,4,5,6,7,8,9,10]
L = list(range(1,11,1))
print(L)

# 3 4 5
print(L[2])
print(L[3])
print(L[4])
print(L[2:5])
# 2 4 6 8 10
print(L[1::2])

# 9 7 5 3 1
print(L[-2::-2])

# 4 100 5
# L[4:4] = [100]
L.insert(4,100)

# 맨 뒤 200

# L[11:11] = [200]
L.append(200)
print(L)

result = 77 in L
print(result)

# 숫자 입력:3
# 3은 리스트에 있음
#
# 숫자 입력:30
# 30은 리스트에 없음

su =int(input("숫자 입력:"))
result =su in L
if result:
    print(su, "는 리스트에 있음")
else:
    print(su, "는 리스트에 없음")


L = [i*i for i in range(1,11)] # [1 2 3]
print(L)

L = [i+3 for i in [10,20,30]]
print(L)

L = [i for i in range(1,11) if i%3==0]
print(L)