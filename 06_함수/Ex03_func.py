def recursive(n): # 정의
    if n == 1:
        return n
    return n + recursive(n - 1) # 재귀호출

print(recursive(5))
# 5 4 3 2 1

print()
# 정수 2개 입력 (a=3,b=4)
# 3의 4승 구하기
# 3*3^3
# 3*3^2
# 3*3^1
# 3*3^0
# 1

a = int(input('숫자1:')) # 3
b = int(input('숫자2:')) # 3

def func(x, y):
    if y == 0:
        return 0
    else:
        return x * func(x, y - 1)

print(func(a, b))


