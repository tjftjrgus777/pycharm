def minus(a,b):
    return a - b

print(minus(1,2))
print(minus(a=10,b=3))
print(minus(b=3,a=10))

print()

def func1(x,y=5,z=10): # default값
    return x+y+z

print(func1(1,2,3))
print(func1(1,2)) # default값을 설정하면 함수 인자를 전부 다 전달하지 않아도 됨
print(func1(1)) # 기본값은 끝에서 부터 채워 넣어야 함 건너뛰면 에러가 남
print(func1(1)) #

print()

def func2(*v): # *v 하면 튜플 형태로 변수의 개수에 상관없이 인자를 전부 받는다
    print(v, type(v))
    for i in v:
        print(i,'/',end=' ')
    print()


func2(1,2)
func2(1,2,3,4,5)
func2()
func2([1,2,3],(4,5,6))
func2('banana','apple','orange')



print()

def func3(a, *v): # *v 앞에 a변수를 넣는 이유는 최소 한개의 인자를 받는 함수를 만들떄 이렇게 한다
    print(a, v, type(v))
    for i in v:
        print(i,'/',end=' ')
    print()


func3(1)
func3(1,2)
func3(1,2,3,4,5)
# func3()
func3([1,2,3],(4,5,6))
func3('banana','apple','orange')

print()

def func4(a,b,c):
    print(a,b,c)

t = (10,20,30)
func4(t[0],t[1],t[2])
print()

def func5(x):
    print(x)

t = (10,20,30)
func5(t)
print()

def func6(a,b,c):
    print(a,b,c)

t=(10,20,30)
func6(*t) # 튜플을 통째로 보내서 함수에서 인자하나로 인식해서 에러가 나지만 앞에 *를 해주면 하나씩 꺼내서 보내준다
print()

d = {'a': 10, 'b': 20, 'c': 30}
def func7(w):
    print(w)

func7(d)
print()

def func8(a,b,c):
    print(a,b,c)

func8(*d) # 함수 정의에서 사용하는 인자와 넘겨받는 인자의 키 값이 달라도 상관없음
func8(**d) # 주의할 점: 함수 정의 과정에서 사용하는 인자와 호출과정에서 넘겨받는 인자의 키 값이 다르면 에러가 남