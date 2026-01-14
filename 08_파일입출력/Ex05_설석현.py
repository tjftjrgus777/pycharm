# from importlib.metadata import pass_none

# 폴더 하이라이트
# 파이썬 코드는 파일 입출력(read, write, seek, tell) 및 단어장 프로그램의 기능 시연을 포함합니다.

# C:\Users\260103\AppData\Local\Programs\Python\Python311\python.exe C:\Users\260103\Downloads\수업자료\Python_my\Python_my_2025_1019\Python_my_2025_1019\08_화일입출력\Ex12_file_IO.py
# 메뉴 선택(1:단어입력, 2:단어검색, 3:단어수정, 4:단어삭제, 5:단어출력,  6:종료) >> 5
# 단어/뜻
# 등록된 단어가 없습니다.
#
# 메뉴 선택(1:단어입력, 2:단어검색, 3:단어수정, 4:단어삭제, 5:단어출력,  6:종료) >> 1
# 단어 :sky
# 뜻:뜻
# 메뉴 선택(1:단어입력, 2:단어검색, 3:단어수정, 4:단어삭제, 5:단어출력,  6:종료) >> 1
# 단어 :desk
# 뜻:책상
# 메뉴 선택(1:단어입력, 2:단어검색, 3:단어수정, 4:단어삭제, 5:단어출력,  6:종료) >> 5
# 단어/뜻
# sky/뜻
# desk/책상
# 메뉴 선택(1:단어입력, 2:단어검색, 3:단어수정, 4:단어삭제, 5:단어출력,  6:종료) >> 2
# 검색할 단어 :hand
# 찾는 단어 없음
#
# 메뉴 선택(1:단어입력, 2:단어검색, 3:단어수정, 4:단어삭제, 5:단어출력,  6:종료) >> 2
# 검색할 단어 :desk
# desk 의 뜻 :  책상
#
# 메뉴 선택(1:단어입력, 2:단어검색, 3:단어수정, 4:단어삭제, 5:단어출력,  6:종료) >> 5
# 단어/뜻
# sky/뜻
# desk/책상
# 메뉴 선택(1:단어입력, 2:단어검색, 3:단어수정, 4:단어삭제, 5:단어출력,  6:종료) >> 3
# d: {'sky': '뜻'}
# d: {'sky': '뜻', 'desk': '책상'}
# 수정할 단어 입력 : hand
# 수정할 단어 없음
#
# 메뉴 선택(1:단어입력, 2:단어검색, 3:단어수정, 4:단어삭제, 5:단어출력,  6:종료) >> 3
# d: {'sky': '뜻'}
# d: {'sky': '뜻', 'desk': '책상'}
# 수정할 단어 입력 : sky
# 수정할 뜻 입력 : 하늘
# 메뉴 선택(1:단어입력, 2:단어검색, 3:단어수정, 4:단어삭제, 5:단어출력,  6:종료) >> 5
# 단어/뜻
# sky/하늘
# desk/책상
# 메뉴 선택(1:단어입력, 2:단어검색, 3:단어수정, 4:단어삭제, 5:단어출력,  6:종료) >> 4
# 삭제할 단어 입력 : hand
#
# 삭제할 단어 없음
#
# 메뉴 선택(1:단어입력, 2:단어검색, 3:단어수정, 4:단어삭제, 5:단어출력,  6:종료) >> 4
# 삭제할 단어 입력 : desk
#
# 메뉴 선택(1:단어입력, 2:단어검색, 3:단어수정, 4:단어삭제, 5:단어출력,  6:종료) >> 5
# 단어/뜻
# sky/하늘
# 메뉴 선택(1:단어입력, 2:단어검색, 3:단어수정, 4:단어삭제, 5:단어출력,  6:종료) >> 7
# 1~6만 입력 가능
#
# 메뉴 선택(1:단어입력, 2:단어검색, 3:단어수정, 4:단어삭제, 5:단어출력,  6:종료) >> 6
# 프로그램 종료
#
import os

FILE_NAME = "io.txt"
d = {}

if os.path.exists(FILE_NAME):
    with open(FILE_NAME, 'r', encoding='utf-8') as f:
        for line in f:
            if '/' in line:
                word, mean = line.strip().split('/')
                d[word] = mean

def save_to_file():
    with open(FILE_NAME, 'w', encoding='utf-8') as f:
        for word, mean in d.items():
            f.write(f"{word}/{mean}\n")

while True:
    print()
    num = int(input('메뉴 선택(1:단어입력, 2:단어검색, 3:단어수정, 4:단어삭제, 5:단어출력, 6:종료) >> '))

    if num == 1:
        word = input("단어 : ")
        mean = input("뜻 : ")
        d[word] = mean
        save_to_file()

    elif num == 2:
        word = input("검색할 단어 : ")
        if word in d:
            print(f"{word} 의 뜻 : {d[word]}")
        else:
            print("찾는 단어 없음")

    elif num == 3:
        word = input("수정할 단어 입력 : ")
        if word in d:
            mean = input("수정할 뜻 입력 : ")
            d[word] = mean
            save_to_file()
        else:
            print("수정할 단어 없음")

    elif num == 4:
        word = input("삭제할 단어 입력 : ")
        if word in d:
            del d[word]
            save_to_file()
        else:
            print("삭제할 단어 없음")

    elif num == 5:
        print("단어/뜻")
        if not d:
            print("등록된 단어가 없습니다.")
        else:
            for word, mean in d.items():
                print(f"{word} / {mean}")

    elif num == 6:
        print("프로그램 종료")
        break
    else:
        print("1~6 사이의 숫자만 입력해주세요.")