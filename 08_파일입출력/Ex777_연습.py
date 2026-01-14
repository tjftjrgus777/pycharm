import os






d = {}
File_Name = 'io.txt'
# if os.path.exists(File_Name):


def file_save():
    with open(File_Name,'w', encoding='utf-8') as f:
        for word,mean in d.items():
            f.write(word+'\t'+mean+'\n')


while True:
    num = int(input("메뉴 선택(1:단어입력, 2:단어검색, 3:단어수정, 4:단어삭제, 5:단어출력,  6:종료) >>"))
    if num == 1:
        word = input('단어:')
        mean = input('뜻:')
        d[word] = mean
        file_save()
    elif num == 2:
        word = input('검색할 단어:')
        if word in d:
            print(f"{word}의 뜻:{d[word]}")
        else:
            print("찾는 단어 없음")
    elif num == 3:
        word = input("수정할 단어 입력:")
        if word in d:
            mean = input("수정할 뜻 입력:")
            d[word] = mean
            file_save()
        else:
            print("수정할 단어 없음")
    elif num == 4:
        word = input("삭제할 단어 입력:")
        if word in d:
            del d[word]
            file_save()
        else:
            print("삭제할 단어 없음")
    elif num == 5:
        print("단어/뜻")
        for word,mean in d.items():
            print(f"{word}\ {mean}")
    elif num == 6:
        print('프로그램 종료')
        break
    else:
        print("1~6만 입력 가능")