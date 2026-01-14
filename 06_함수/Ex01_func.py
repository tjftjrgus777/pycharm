t1 = 1+2+3+4+5
print(t1)
t2 = 12+32+43+54+64
print(t2)


# 함수function
def add(a,b,c,d,x): # add 상자(함수) 만들었다.(정의)
    return  a+b+c+d+x # 호출한 곳으로 리턴한다.

result = add(1,2,3,4,5) # 함수 호출, 5개를 전달인자
print(result)

print(add(20,30,23,42,534))

def func1(): #func1 함수 정의
    print('func1함수 정의')
    return # 호출한 곳으로 돌아간다. 이떄 반환값이 없으면 return을 구지 안써도 됨


func1() # func1함수 호출 => 정의된 메모리 주소로 실행 위치를 옮긴다
func1() # func1함수 호출
func1() # func1함수 호출

print('-------------------')

def func2(x,y):
    if x>y:
        return x
    else:
        return y



result = func2(3,5)
print(result)
result = func2(-9,-2)
print(result)

print('-------------------')

def func3(): #func3 정의
    print('func3-1')
    func4() #func4 호출
    print('func3-2')
    # return

def func4(): # func4 정의
    print('func4')
    return

func3() # func3 호출