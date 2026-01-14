d = {'kim':30,'park':25,'choi':47}
print(d)

d2 = {'kim':70,'junh':10,'hong':50}
print(d2)

d.update(d2)
print(d)
print(d2)

# d.clear()
# print(d)

del d['kim']
print(d)

del d
# print(d)