import numpy as np

arr = np.array([1.57,2.48,3.93,4.33,-1.57,-2.48])
print("arr:",arr)

result = np.ceil(arr) # 무조건 올림 함수
print("result:",result)

result = np.floor(arr) # 내림 함수
print("result:",result)

result = np.trunc(arr)  # 소수점 아래 그냥 무조건 버림
print("result:",result)

result = np.round(arr)  # 반올림 함수 양수일때는 올림 음수는 내림 , 소수점 밑에 1번쨰 올릴지 말지 결정
print("result:",result)

result = np.round(arr,1)  # 소수점 밑에 2번쨰 자리를 보고 소수점 1의 자리를 어떻게 할건지 결정
print("result:",result)

# result = np.sqrt(arr) # sqrt(4) 루트함수 , 양수일때만 하는게 좋음 음수는  nan이 뜨긴 하는데 에러가 남
# print("result:",result)

result = np.square(arr) # 제곱함수
print("result:",result)

result = np.sum(arr)
print("result:",result)

arr2 = np.sum(arr), np.average(arr), np.min(arr), np.max(arr)
print("arr2:",arr2)

result = np.abs(arr) # 절대값 구하는 함수
print("abs result:",result)

arr = np.array([1.57,2.48,3.93,4.33,-1.57,-2.48])
arr2 = np.array([1.43,2.54,3.12,4.2,-1.97,-2.78])

result = np.maximum(arr,arr2)
print("maximum result:",result)

result = np.minimum(arr,arr2)
print("minimum result:",result)

arr = np.array([[1,2],[3,4]])
print("arr:\n",arr)

print("1:", np.sum(arr))
print("2:", np.sum(arr, axis=0))
print("3:", np.sum(arr, axis=1))

print("4:", np.mean(arr))
print("5:", np.mean(arr, axis=0))
print("6:", np.mean(arr, axis=1))

print()
# np.random.seed(0) # 씨앗값을 고정해서 항상 같은 난수가 나옴
v = np.random.random() * 10
print("v:",v)
print("v:",int(np.floor(v))) # 0~9
print("v:",int(np.trunc(v))) # 0~9
print("v:",int(np.round(v))) # 0~9
# 0*10<= 5.488 < 1*10
# 시간+3*43/12-3
# floor(0)<= v < floor(1)
# 0 <= v < 1  ,  0 <= v < 0???? 강사님이 적었는데 말이 되나 이게

# 1~45
v = np.random.random()
print(int(v * 45)+1)
# 0*45 <= v <= 1*45
# (int)0~ (int)44.99999
# 0+1~44+1
# 1~45 => 45-1+1

# 3~8 정수 난수
v = np.random.random()
print(int(v*6)+3)

v = np.random.random(5)
print('v:',v)

import random
print(random.randrange(1,3))
print(random.randrange(1,10,3)) # 1 4 7 이중에서 나옴

print('-------------')

lotto = [] # 1~45 정수 6개
for i in range(6):
    num = random.randrange(1,46)
    lotto.append(num)

print('lotto:',lotto)
# count = 0
# while True:
#     num = random.randrange(1,46)
#     for l in lotto:
#         if num == l:
#             continue
#         else:
#             lotto.append(num)
#             count += 1
#             break
#     if count == 6:
#         break
# print('lotto:',lotto)

lotto = []
while len(lotto) != 6:
    num = random.randrange(1,46)
    print('num:',num)
    if num not in lotto:
        lotto.append(num)
print('lotto:',lotto)
print('--------------')

print(random.sample(range(1,10),6))

my = [] # 6개 넣기
while len(my) != 6:
    su = int(input('1~45 수 입력 : '))
    try:
        if su < 1 or su > 45:
            raise TypeError
        if su in my:
            raise NameError
    except TypeError:
        print('1~45사이의 수만 입력해야 합니다.')
    except NameError:
        print('이미 입력한 수입니다.')
    else:
        my.append(su)
print('my: ', my)

count = 0
for i in lotto:
    for j in my:
        if i == j:
            count += 1


if count == 6:
    print('1등입니다.')
elif count == 5:
    print('2등입니다.')
elif count == 4:
    print('3등입니다')
elif count == 3:
    print('4등입니다.')
else :
    print("낙첨입니다")


print(np.random.randint(1,30,(2,3)))
