# a = 10
# b = "아이유"
# c = 158.2
# d = 54.3
# e = "서울"

# a2 = 20
# e2 = "부산"

name = ""
age = ""
def func(a,b):
    pass

func(10,"효연") #호출

class Person:
    lastname = '김' #클래스 변수

    def setName(self, name,age):
        print("self:",self)
        self.name = name
        self.fullName = self.lastname + name
        return self.fullName

p1 = Person() # Person 클래스 객체생성
print('p1:', p1)
p1.name = "서현"
p1.age = 11
print('p1.name:', p1.name)
print('p1.age:', p1.age)

print('p1.lastname:',p1.lastname)
fn1 = p1.setName('윤아',30) # 호출
print('fn1:', fn1)

p2 = Person()
print('p2:', p2)
p2.name = "써니"
p2.age = 22
print('p2.name:', p2.name)
print('p2.age:', p2.age)
p2.setName("써니",20)