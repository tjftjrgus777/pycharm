
# 3 10 => 13
# a b  => 값이 적절하지 않습니다.

try:
    num1 = int(input('숫자1:'))
    num2 = int(input('숫자2:'))
except ValueError:
    print("값이 적절하지 않습니다")
else:
    print(num1 + num2)

print('-----------------')

# test1.txt 'r'
#
# 파일이 있으면 이 파일의 내용을 콘솔창에 출력
# 파일이 없으면 파일 발견 못함 출력
import os
try:
    fr = open("test1.txt", 'r')
    print(fr.read())
    # if os.path.exists("test1.txt"):
    #     with open("test1.txt",'r',encoding="utf-8") as fr:
    #         print(fr.read())
    # else:
    #     print('파일 발견 못함')
except FileNotFoundError:
    print('파일 발견 못함')
else:
    fr.close()

print('-----------------')

try:
    num1 = int(input('숫자1:')) # int(abc)
    num2 = int(input('숫자2:'))

    if num1 < 0 or num2<0:
        raise ArithmeticError('음수 입력함')

except ArithmeticError as e: # 예외 이름을 구체적으로 작성안하면 뭐드 에러를 잡아줌
    print("except 예외발생함",e)
else:
    print('문제 없음', (num1+num2))