# 5를 보냈을 때 25를 보내주는 함수 정의하기

def fun1(a):
    return a**2

print(fun1(5))

# lambda 함수

# lambda 변수: 반환값
f = lambda x:x**2
print(f(4))

b = lambda q,w:q+w
result = b(10,20)
print(result)

f=lambda a,b : a if a > b else b
print(f(10,3))

def fun3(a,b):
    return a+b, a-b, a*b, a/b

s = fun3(10,4)
print(s)
print(s[0])

q,w,e,r = fun3(10,4)
print(q,w,e,r)