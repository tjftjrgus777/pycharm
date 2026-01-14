fr = open('sungjuk.txt','r',encoding='utf-8')
fw = open('sungjuk_write.txt','w',encoding='utf-8')

line = fr.readline()
fw.write(line)
fw.seek(fw.tell()-2)
fw.write('합계\n')

for line in fr.readlines():
    s = line.split(' ')
    # total = sum([int(n) for n in s[1:4]])
    total = sum(map(int, s[1:]))

    # print('1:',fw.tell())
    print(line,end='')
    fw.write(line)
    fw.seek(fw.tell()-2)
    fw.write('\t'+ str(total) +'\n') # 여기서는 + 기호만 할 수 있다
    # print('2:',fw.tell())




fr.close()
fw.close()