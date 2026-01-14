class Lion:
    def __init__(self):
        print('Lion')
    def bite(self):
        print('Lion bite')
    def cry(self):
        print('Lion cry')

class Tiger:
    def __init__(self):
        print('Tiger')
    def jump(self):
        print('Tiger jump')
    def cry(self):
        print('Tiger cry')

class Liger(Tiger,Lion): # 부모가 같은 함수를 가지고 있으면 먼저 매개변수를 작성한 부모의 함수를 사용한다
    def play(self):
        print('Liger play')

# 라이언의 bite()
# 타이거의 cry()
# 라이거의 play()
lion = Lion()
lion.bite()
tiger = Tiger()
tiger.cry()
liger = Liger()
liger.play()
liger.jump()
liger.cry()