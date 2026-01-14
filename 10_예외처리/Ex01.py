x = 16
y = 5
L = [10,20,30]
# print(x / y)
# print(x // y)
# print(123)
print(L[2])
# print(L[3])
# try :
#     예외가 발생할수 있는 의심가는 코드
# except 예외명 :
#     예외 처리하는 코드
# else:
#     정상일 때 처리되는 코드
# finally:
#     무조건 처리

try:   # try이 문에서 예외코드 중에서 하나만 잡는다 예외가 발생해도 그 밑에 있는 코드를 점프하고 except문으로 이동함
    print(x / y)
    print('1234')
    print(L[0])

    # print('a'+3)
    print(int('b')+4)
except ZeroDivisionError as err:
    print("ZeroDivisionError 발생함", err)
except IndexError:
    print("IndexError 발생함")
except TypeError:
    print("TypeError 발생함")
except ValueError as err:
    print("ValueError 발생함", err)
except :
    print("그 밖의 예외 처리") # 그 밖의 모든 예외는 항상 맨 뒤에 써야함 만약 위에 쓰면 밑에 있는 예외코드가 실행이 안됨
else:
    print("예외 발생 안함, 정상처리됨")
finally:
    print("finally는 무조건 처리됨")
