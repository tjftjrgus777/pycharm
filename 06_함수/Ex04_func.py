x = 10 # 전역변수
def func():
    y=20 # 지역변수
    # x=30 # 지역변수
    # x = x+3
    print('x:', x, 'y:', y)

func()
# print('x:',x, 'y:',y)
print('x:',x)
# ~~
print('------------------------')

n=10
def func2(n): # 매개변수, 지역변수
    print('n:',n)
    n = n*3
    print('n2:',n)

func2(n)
print('func2밖:',n)

print('------------------')
b=10
def func3(n):
    print('n3:',n)
    global b
    b=20
    print('b:',b)

func3(b)
print('func3밖 b:',b)