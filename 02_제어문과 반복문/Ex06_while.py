# 1~10 출력

for i in range(1,11):
    print(i,end=" ")
print()
print('----------------')

# while 조건:
#      참일때 실행할문장1
#      참일때 실행할문장2
#          :

i=1
while i<=10:
    print(i,end=" ")
    i = i+1
print()
print('----------------')

# 10~1 출력

i = 10
while i>0:
    print(i,end=" ")
    i = i-1
print()
print('----------------')

i = 1
total = 0
while i<=5:
    jumsu = input('점수입력:')
    total += int(jumsu)
    i = i+1
print('total',total)

i = 1
total = 0
while True:
    jumsu = int(input('점수입력:'))
    if jumsu < 0:
        break
print('----------------')
# 음수 전까지의 점수 합계, 평균
# print('while문 밖')

total = 0
count = 0
while True:
    jumsu = int(input('점수입력:'))
    if jumsu < 0:
        break;
    count += 1
    total += jumsu
print('total=',total,'averge=', total/count)

# 1 5
# 1 6
# 1 7
#
# 2 5
# 2 6
# 2 7

i = 1
j = 5
while i<3:
    j = 5
    while j <8:
        print(i,j)
        j = j+1
    print()
    i = i+1
print('----------')

# i =1 j =5 6 7 8
# i =2 j =5 6 7 8

# 이중 while 구구단
dan =2
i = 1
while dan <10:
    while i<10:
        print(dan,'*',i,'=',dan*i)
        i = i+1
    print()
    dan = dan + 1
    i = 1


