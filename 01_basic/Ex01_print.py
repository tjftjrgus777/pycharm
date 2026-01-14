print(123)
print('123')
print('가나다')
# 숫자는 '' 로 둘러싸지 않아도 되지만
# 문자는 반드시 ''로 둘러싸야 한다.
print("abc")
print('재미있는' '파이썬' '공부')
print('재미있는' + '파이썬' + '공부')
print('재미있는' , '파이썬' , '공부')
print(1+2)
print('1' + '2')
print('1+2')
print(type(1))
print(type('1'))
print(10 + int('20')) #10 + 20
print('10'+ str(20)) # '10'+'20'
# print('10'+20) error

a=10 # a변수에 10을 넣었다.
b=20
print('a')
print(a)
# print(c)
print('a+b')
print(a+b)
print(a-b)
print(a*b)
print(a/b)
# 10+20=30입니다.
print(str(a) + "+" + str(b) + "=" + str(a+b) + '입니다.') # 변수 문자열
# '10' + '20' = '30' '입니다.'


print(str(a) + '-' + str(b) + '=' + str(a-b) + '입니다.')
print()
print(1)
#서식문자
#정수 : %d
#실수 : %f
#문자열 : %s
print("%d" % a)
print("%d + %d = %d" % (a,b,a+b))
# 10-20=-10
print("%d - %d = %d" % (a,b,a-b))
print("%d * %d = %d" % (a,b,a*b))
print("%d / %d = %d" % (a,b,a/b))
print("%d / %d = %f" % (a,b,a/b))
print("%d / %d = %.2f" % (a,b,a/b))
c = '아이유'
print('저의 이름은 %s입니다.' % c)

print()
print('{} 더하기 {}는 {}입니다.'.format(a,b,a+b))
# () {} []

print(15/6)
print(15//6)
print(15%6)
print(divmod(15,6))
print()

a=20
print(a)
b=6
#a = a+b
a += b
print("a=" + str(a))
print("a=" , a)

# a=a-b
a -= b
print('a=',a)
print()

print(6 == 9)
print(6 != 9)
d = 6 == 9
# d = False
print("d:",d)
e = True
print(type(e))
# 주석 많이 달기 위에 true 따움표 있으면 문자열 없으면 bool타입
print(3>5)
print(3<=3)

a=2
b=3
c = a**b
print("c:",c)

c = a > 0 and b<10 # T and F
print("c:",c)
# T and T = T
# T and F = F
# F and T = F
# F and F = F

c = a > 0 or b<10 # T or F
print("c:",c)
# T or T = T
# T or F = T
# F or T = T
# F or F = F

c = not(a<0)
print("c:",c)

print(1,end='*')
print(2,end=' ')
print(3)


# 단축키
# 주석 : ctrl+/
# 실행 : ctrl+shift+f10
# 복사 : ctrl+c
# 붙여넎기 : ctrl+v
# 복사+붙여넣기 : ctrl+d
# 잘라내기 : ctrl+x
# 잘라내기+붙여넣기:블럭잡고 ctrl+shift+방향키
