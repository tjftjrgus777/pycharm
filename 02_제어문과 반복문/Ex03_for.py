# 1~10 합계 출력 for
total = 0
for i in range(1,11,1):
    total += i
print(total)

even = 0
odd = 0
#1= 1~10 짝수의 합, 홀수의 합
for i in range(1,11,1):
    if i % 2 == 0:
        even +=i
    else :
        odd +=i
print(even , odd)

print('----------------')

print(3*4)
print('3'*4)
print('#'*10)

dan = int(input('단 입력:')) #'3'

# 3*1 =3
# 3*2 =6
# 3*9 =27
for i in range(1,10):
    print(str(dan) + '*' + str(i) + ' = ' + str(dan * i))