
# kim 계좌 01234-332 100000
# park 계좌 9876-232 100000

class Bank:
    rate = 0.3

    # def __init__(self): 객체를 생성할때 생성자가 없으면 기본으로 들어가지만 없으면 생성되지 않음
    def __init__(self,money): # 생성자 객체를 만들 때 호출이 됨
        self.money = money # 멤버 변수
        print('__init')

    def save(self):
        self.money = self.money + (self.money * Bank.rate)
        print(self.money)
    def show(self):
        print(self.money)

kim = Bank(10000)
kim.save()
# kim.__init__(100)

park = Bank(20000)
park.save()