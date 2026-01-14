class NumBox:
    def __init__(self, num):
        self.num = num
        self.num2 = num

    def __add__(self,num):
        self.num += num
        return '더하기(__add__)' + str(self.num)

    def __radd__(self,num):
        self.num += num
        return '더하기(__add__)' + str(self.num)

    def __sub__(self,num):
        self.num -= num
        return '빼기(__sub__)' + str(self.num)

print(1+2)
print("ab"+ "cd")
print("ab"+str(34))
print(int("12")+34)

num = NumBox(30)
print(num.num)
print(num.num2)

print(num.num + 10)
print(num + 10) # 참조변수에 + 하면 __add__호출된다
# 이렇게 연산자가 내가 아는 + 하기가 아니fk __add__함수가 호출된거 같아서 연산자 오버로딩이라고 한다
print(10 + num) # 숫자가 먼저오면 에러가 생김 그래서 radd로 해야함

print(num - 10)