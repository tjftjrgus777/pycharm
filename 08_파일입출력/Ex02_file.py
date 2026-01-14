
# f = open('text.txt', 'w') # open 함수 사용하면 없을 경우 새로 생성 있으면 열고 뒤에 w 는 용도 안에 있는 내용을 싹지우고 새로 만듬
f = open('test.txt', 'a')
# a:append 파일없을 때: 그냥 생성하고 , 파일 존재할 때: 기존에 있던 내용에 추가
# w:write  파일없을 때: 그냥 생성하고, 파일 존재할 때: 기존에 있던 내용 삭제하고 새로 만듬
# r:read
print(type(f))
f.write('hello')
print(type(f))
f.write('world')
print(type(f))
# f.write('하하하')
f.close()

f2 = open('test2.txt', 'r')  # 읽기 위해서 여는건 파일이 없으면 안되고 존재해야함
pos = f2.tell()
print('pos1:', pos)
# 파일포인터

s = f2.read()
print("s1:",s)

pos = f2.tell()
print('pos2:', pos) # 23

f2.seek(2)
pos = f2.tell()
print('pos2:', pos)

s = f2.read()
print("s2:",s)

f2.close()
