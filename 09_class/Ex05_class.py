# 상속
class Super:
    def __init__(self):
        print('Supper __init__')
    def show(self):
        print('Supper show()')

class Sub1:
    def __init__(self):
        print('Sub1 __init__')
        Super.__init__(self)

    def show(self):
        print('Sub1 show()')
        Super.show(self)

class Sub2(Super): # class 자식클래스(부모클래스)
    def __init__(self):
        print('Sub2 __init__') # 생성자를 작성하지 않으면 부모생성자까지 같이 호출함
        # Super.__init__(self) 생성자를 내가 쓰면 부모 생성자는 호출하지 않음
        super().__init__()  # 부모 생성자를 직접 작성할 떄 self 받으면 안됨

    def show(self):
        print('Sub2 show()')
        # Super.show(self)
        super().show()
sp = Super()
sp.show()

print('-------------------')
sb1 = Sub1()
sb1.show()

print('-------------------')
sb2 = Sub2()
sb2.show()
