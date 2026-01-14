# *** 2 단***
# 2 * 1 = 2
# 2 * 2 = 4
# ---------
# *** 4 단***
# 4 * 1 = 4
# 4 * 2 = 8
# 4 * 3 = 12
# 4 * 4 = 16
# ---------
# *** 6 단***
# 6 * 1 = 6
# 6 * 2 = 12
# 6 * 3 = 18
# 6 * 4 = 24
# 6 * 5 = 30
# 6 * 6 = 36
# ---------

for i in range(2,10):
    if i % 2 == 0:
        print('***',i,'단***' )
        for j in range(1,10):
            if j <= i:
                print(i,'*',j,'=',i*j)
        print('---------')

#break,continue
dan = 2
i = 0
while True:
    if dan > 9:
        break
    if dan % 2 != 0:
        dan += 1
        continue
    print('***', dan, '단***')
    for j in range(1, 10):
        if j <= dan:
            print(dan, '*', j, '=', dan * j)
    dan += 1
    print('---------')


