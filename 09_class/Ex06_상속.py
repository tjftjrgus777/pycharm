class Person:

    def __init__(self):
        print('__init__')

    def __init__(self, name, phone):
        print('__init__(self, name, phone)')
        self.name = name
        self.phone = phone

    def __str__(self):
        return self.name + ' ' + self.phone


class Employee(Person):
    def __init__(self, name,phone,position,salary):
        # self.name = name
        # self.phone = phone

        # Person.__init__(self,name,phone)
        super().__init__(name,phone)

        self.position = position
        self.salary = salary

    def show(self):
        print('%s %s %s %d' % (self.name, self.phone, self.position, self.salary))

    def __str__(self):
        return Person.__str__(self) + ' ' + self.position + ' ' + str(self.salary)

class Student(Person):
    def __init__(self, name,phone,school):
        # self.name = name
        # self.phone = phone
        super().__init__(name,phone)
        self.school = school

    def show(self):
        print('%s %s %s' % (self.name, self.phone, self.school))

    def __str__(self):
        return Person.__str__(self) + ' ' + self.school

# Person()
# e1,s1 객체를 관리하는 참조변수
Person('이름','1234')
e1 = Employee('제니','1234','대리',300)
s1 = Student('로제','9876','메티코')

print(e1.name)
print(e1.phone)
print(e1.position)
print(e1.salary)
print('------------')
print(s1.name)
print(s1.phone)
print(s1.school)
print()

e1.show()
s1.show()
print()

# print(e1.__str__())  __str__() 정의를 했으면 이게 나오고 안했으면 주소가 나옴
# print(s1.__str__())
print(e1)
print(s1)