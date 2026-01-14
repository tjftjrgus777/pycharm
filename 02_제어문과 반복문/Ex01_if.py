# if 조건 :
#     조건이 참일때 실행할 문장
# else :
#     조건이 참이 아닐때 실행할 문장
# 조건과 상관없이 무조건 실행할 문장

su = 10
if su % 2 == 0:
    print(su , '은 짝수')
    print('하하하')

print('무조건 실행할 문장')
print('---------------')

su = 11
if su % 2 == 0:
    print(su , '은 짝수')
    print('하하하')
else:
    print(su,'는 홀수')
    print('호호호')

print('무조건 실행할 문장')
print('---------------')

jumsu = int(input('점수 입력:')) # '95' => 95
print('입력한 점수:', jumsu)

if jumsu >=90 : # '95'>=90
    print('A학점')
elif jumsu >= 80 : # else if 80~89점
    print('B학점')
elif jumsu >= 70 : # 70~79
    print('C학점')
elif jumsu >= 60 : # 60~69
    print('D학점')
else :
    print('F학점')

print('무조건 실행할 문장')

# 숫자 입력
# 5의 배수입니다.
# 10의 배수입니다.

su = int(input('숫자 입력:'))
if su % 5 == 0 :
    print(su, '는 5의 배수입니다')
if su % 10 == 0 :
    print(su, '은 10의 배수입니다')

# 나이와 키를 입력
# 나이는 10살 이상이고
# 키는 120 이상이면 놀이기구 탑승가능
# 둘 중 하나라도 만족하지 못하면 탑승 불가능 출력

age = int(input('나이:'))
height = float(input('키:'))

if age >= 10 and height >= 120 :
    print('탑승 가능')
else:
    print('탑승 불가능')

print('--------------------')
# 과일 이름 입력
# apple : 1000원입니다.
# banana : 2000원입니다.
# orange : 3000원입니다.
# 그 밖의 과일은 5000원입니다. 출력

fruit = input('과일 이름 입력: ')
if fruit == 'apple':
    # print('1000원입니다.')
    price = 1000
elif fruit == 'banana':
    # print('2000원입니다.')
    price = 2000
elif fruit == 'orange':
    # print('3000원입니다.')
    price = 3000
else:
    print('그 밖의 과일은 5000원입니다.')
    price = 5000
print(fruit, ':',price,'입니다.')


# 나이와 키를 입력
# 나이는 10살 이상이고
# 키는 120 이상이면 놀이기구 탑승가능
# 둘 중 하나라도 만족하지 못하면 탑승 불가능 출력

age = int(input("나이:"))
height = int(input("키:"))

if age >= 10 and height >= 120 :
    print('탑승가능')
else:
    print('탑승 불가')





