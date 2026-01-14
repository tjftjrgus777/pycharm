# 3단


for i in range(1,10):
    # print(dan, "*" , i, '=', dan*i)
    data = '3 * {} = {}'.format( i,3*i)
    print(data)

f = open('gugudan.txt', 'w')
for i in range(1,10):
    data = '3 * {} = {}\n'.format(i,3*i)
    f.write(data)
f.close()
print('-------------------')


f3 = open('gugudan.txt', 'r')  # r 모드는 구지 안써도 됨 default 값이 r임
s = f3.read() # s는 문자열 타입임
pos = f3.tell()
print('pos1:', pos)
print(s)
f3.seek(0) # 파일 포인터의 위치를 결정

f3.close()

print('-------------------')

f3 = open('gugudan.txt', 'r')  # r 모드는 구지 안써도 됨 default 값이 r임
s = f3.readline() # s는 문자열 타입임
print(s)
print(type(s))
f3.close()
print('--------------------')

f3 = open('gugudan.txt', 'r')
while True:
    s = f3.readline() #  readline 함수는 한 줄을 통째로 입력받는데 이 때  \n 개행문자도 같이 받으니 출력할 때 조심할것
    print(s,end='')
    if s == '': break
f.close()
print('--------------------')

f3 =open('gugudan.txt', 'r')
s = f3.readlines()
print(s)
print(type(s))
f3.seek(0)
for line in f3.readlines():
    print(line,end='')

f3.close()