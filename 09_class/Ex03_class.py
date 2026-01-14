# 생성자를 통해서 name에 이름을 넣고
# show() name 출력

class Member:
    def __init__(self,name):
        self.name = name
    def show(self):
        print(self.name)

if __name__ == '__main__':
    a1 = Member("jay")
    a1.show()
    # print(a1.show())




