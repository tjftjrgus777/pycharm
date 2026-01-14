
class Book:
    def __init__(self,title,author,price):
        self.title = title
        self.author = author
        self.price = price

    def __str__(self):
        # return self.title + ' ' + self.author + ' ' + str(self.price)
        return f"제목:{self.title}    |   저자:{self.author}  |     가격:{self.price}"

class BookManager:
    def __init__(self):
        self.books = [] # Book 객체 들어가는 자리
        # [Book(a,b,1000), Book(c,d,2000)]

    def loadFile(self):
        try :
            with open('books.txt','r',encoding='UTF-8') as f:
                for line in f:
                    # 파이썬,윤아,3000
                    # 자바,길동,5000
                    line = line.strip()

                    if not line:
                        continue

                    title, author, price = line.split(',')

                    self.books.append(Book(title,author,price))
                print('파일에서 불러오기 성공')

        except FileNotFoundError :
            print('저장된 파일이 없습니다.')

    def add_book(self,title,author,price):
        # 넘어온 3가지를 Book객체로 만들어서  books에 추가
        self.books.append(Book(title,author,price))
        print('책이 등록되었습니다.')

    def show_all(self):
        if not self.books:
            print('등록된 도서가 없습니다.')
            return

        print('전체 도서 목록')
        for book in self.books:
            # print(book.title+","+book.author+","+book.price)
            print(book)


    def find_book(self,search_title):
        flag = False
        for b in self.books:
            if search_title == b.title :
                print(b)
                flag = True

        if not flag :
            print('찾는 도서 없습니다.')


    def saveFile(self):
        with open('books.txt','w',encoding='UTF-8') as f:
            for b in self.books:
                f.write(f"{b.title},{b.author},{b.price}\n")

        print('파일에 저장되었습니다.')

    def deleteBook(self,delete_title):
        flag = False
        for b in self.books:
            if delete_title == b.title:
                self.books.remove(b)
                print('도서가 삭제되었습니다.')
                flag = True

        if not flag:
            print('찾는 도서 없습니다.')

    def updateBook(self,title,updatePrice):
        for b in self.books:
            if b.title == title :
                b.price = updatePrice
                print(f'{title}의 가격이 수정되었습니다.')
                return

        print('도서를 찾지 못했습니다.')

def main():
    bm = BookManager()
    bm.loadFile()

    while True:
        print('\n[도서 관리 프로그램]')
        print('1. 도서 등록')
        print('2. 전체 도서 보기')
        print('3. 도서 검색')
        print('4. 도서 삭제')
        print('5. 도서 가격 수정')
        print('6. 파일 저장')
        print('7. 종료')

        choice = input('메뉴 선택 : ')
        if choice == '1':
            while True :
                try :
                    title = input('제목:')
                    if len(title) >=5 :
                        raise ValueError
                    else :
                        break
                except ValueError :
                    print('도서 제목은 5글자 미만 입력 가능')

            author = input('저자:')

            while True :
                try :
                    price = int(input('가격:'))
                    bm.add_book(title,author,price)
                    break

                except ValueError :
                    print('가격은 숫자로 입력해야 합니다.')

        elif choice == '2':
            bm.show_all()

        elif choice == '3':
            searchTitle = input('검색할 도서 제목 : ')
            bm.find_book(searchTitle)

        elif choice == '4':
            deleteTitle = input('삭제할 도서 제목 : ')
            bm.deleteBook(deleteTitle)

        elif choice == '5':
            flag = False
            title = input('수정할 도서 제목 : ')
            for b in bm.books:
                if b.title == title :
                    flag = True
                    break

            if not flag :
                print(f'{title} 도서 없습니다.')
                continue

            while True :
                try:
                    updatePrice = int(input('수정할 가격 : '))
                    bm.updateBook(title,updatePrice)
                    break

                except ValueError :
                    print('가격은 숫자로 입력해야 합니다.')

        elif choice == '6':
            bm.saveFile()

        elif choice == '7':
            print('프로그램을 종료합니다.')
            break
        else:
            print('1~7만 입력 가능')
main()

#
# 저장된 파일이 없습니다. 새로 시작합니다.
#
# [도서 관리 시스템]
# 1. 도서 등록
# 2. 전체 도서 보기
# 3. 도서 검색
# 4. 도서 삭제
# 5. 도서 가격 수정
# 6. 파일 저장
# 7. 종료
# 메뉴 선택 (1~7): 2
# 등록된 도서가 없습니다.
#
# [도서 관리 시스템]
# 1. 도서 등록
# 2. 전체 도서 보기
# 3. 도서 검색
# 4. 도서 삭제
# 5. 도서 가격 수정
# 6. 파일 저장
# 7. 종료
# 메뉴 선택 (1~7): 1
# 도서 제목: ㄴㅇㄹㄴㄹㄴㄹㄴㄹ
# 도서 제목 5글자 미만 입력 가능
# 도서 제목: 파이썬
# 저자: 윤아
# 가격 (숫자만): ㄴ아ㅓㄹ니
# 가격은 숫자로 입력해야 합니다.
#
# 가격 (숫자만): 1000
# 책이 등록되었습니다.
#
# [도서 관리 시스템]
# 1. 도서 등록
# 2. 전체 도서 보기
# 3. 도서 검색
# 4. 도서 삭제
# 5. 도서 가격 수정
# 6. 파일 저장
# 7. 종료
# 메뉴 선택 (1~7): 1
# 도서 제목: 자바
# 저자: 태연
# 가격 (숫자만): 4000
# 책이 등록되었습니다.
#
# [도서 관리 시스템]
# 1. 도서 등록
# 2. 전체 도서 보기
# 3. 도서 검색
# 4. 도서 삭제
# 5. 도서 가격 수정
# 6. 파일 저장
# 7. 종료
# 메뉴 선택 (1~7): 2
#
# 전체 도서 목록:
# 제목: 파이썬 |  저자: 윤아 |  가격: 1000원
# 제목: 자바 |  저자: 태연 |  가격: 4000원
#
# [도서 관리 시스템]
# 1. 도서 등록
# 2. 전체 도서 보기
# 3. 도서 검색
# 4. 도서 삭제
# 5. 도서 가격 수정
# 6. 파일 저장
# 7. 종료
# 메뉴 선택 (1~7): 3
# 검색할 도서 제목 키워드: ㄴㅇㄴㅇㄹ
# 'ㄴㅇㄴㅇㄹ'에 해당하는 도서를 찾을 수 없습니다.
#
# [도서 관리 시스템]
# 1. 도서 등록
# 2. 전체 도서 보기
# 3. 도서 검색
# 4. 도서 삭제
# 5. 도서 가격 수정
# 6. 파일 저장
# 7. 종료
# 메뉴 선택 (1~7): 3
# 검색할 도서 제목 키워드: 자바
#
#  '자바' 검색 결과:
# 제목: 자바 |  저자: 태연 |  가격: 4000원
# [도서 관리 시스템]
# 1. 도서 등록
# 2. 전체 도서 보기
# 3. 도서 검색
# 4. 도서 삭제
# 5. 도서 가격 수정
# 6. 파일 저장
# 7. 종료
# 메뉴 선택 (1~7): 4
# 삭제할 도서 제목: ㄴㅇㄹㄴㄹ
# 'ㄴㅇㄹㄴㄹ' 도서를 찾을 수 없습니다.
#
# [도서 관리 시스템]
# 1. 도서 등록
# 2. 전체 도서 보기
# 3. 도서 검색
# 4. 도서 삭제
# 5. 도서 가격 수정
# 6. 파일 저장
# 7. 종료
# 메뉴 선택 (1~7): 4
# 삭제할 도서 제목: 자바
# '자바' 도서가 삭제되었습니다.
#
# [도서 관리 시스템]
# 1. 도서 등록
# 2. 전체 도서 보기
# 3. 도서 검색
# 4. 도서 삭제
# 5. 도서 가격 수정
# 6. 파일 저장
# 7. 종료
# 메뉴 선택 (1~7): 2
#
# 전체 도서 목록:
# 제목: 파이썬 |  저자: 윤아 |  가격: 1000원
#
# [도서 관리 시스템]
# 1. 도서 등록
# 2. 전체 도서 보기
# 3. 도서 검색
# 4. 도서 삭제
# 5. 도서 가격 수정
# 6. 파일 저장
# 7. 종료
# 메뉴 선택 (1~7): 5
# 수정할 도서 제목: ㄴㅇㄹㄴㄹ
# 'ㄴㅇㄹㄴㄹ' 도서를 찾을 수 없습니다.
#
# [도서 관리 시스템]
# 1. 도서 등록
# 2. 전체 도서 보기
# 3. 도서 검색
# 4. 도서 삭제
# 5. 도서 가격 수정
# 6. 파일 저장
# 7. 종료
# 메뉴 선택 (1~7): 2
#
# 전체 도서 목록:
# 제목: 파이썬 |  저자: 윤아 |  가격: 1000원
#
# [도서 관리 시스템]
# 1. 도서 등록
# 2. 전체 도서 보기
# 3. 도서 검색
# 4. 도서 삭제
# 5. 도서 가격 수정
# 6. 파일 저장
# 7. 종료
# 메뉴 선택 (1~7): 5
# 수정할 도서 제목: 파이썬
#
# 가격 (숫자만): 가격은 숫자로 입력해야 합니다.
#
# 가격 (숫자만): 3000
# '파이썬'의 가격이 수정되었습니다.
#
# [도서 관리 시스템]
# 1. 도서 등록
# 2. 전체 도서 보기
# 3. 도서 검색
# 4. 도서 삭제
# 5. 도서 가격 수정
# 6. 파일 저장
# 7. 종료
# 메뉴 선택 (1~7): 2
#
# 전체 도서 목록:
# 제목: 파이썬 |  저자: 윤아 |  가격: 3000원
#
# [도서 관리 시스템]
# 1. 도서 등록
# 2. 전체 도서 보기
# 3. 도서 검색
# 4. 도서 삭제
# 5. 도서 가격 수정
# 6. 파일 저장
# 7. 종료
# 메뉴 선택 (1~7): 6
#  텍스트 파일로 저장되었습니다.
#
# [도서 관리 시스템]
# 1. 도서 등록
# 2. 전체 도서 보기
# 3. 도서 검색
# 4. 도서 삭제
# 5. 도서 가격 수정
# 6. 파일 저장
# 7. 종료
# 메뉴 선택 (1~7): 8
# 올바른 메뉴 번호를 입력하세요.
#
# [도서 관리 시스템]
# 1. 도서 등록
# 2. 전체 도서 보기
# 3. 도서 검색
# 4. 도서 삭제
# 5. 도서 가격 수정
# 6. 파일 저장
# 7. 종료
# 메뉴 선택 (1~7): 7
# 프로그램 종료
#
# Process finished with exit code 0
#
# -------------------------------------
#
# 텍스트 파일에서 데이터가 불러왔습니다.=>사전에 넣고 시작하기
#
# [도서 관리 시스템]
# 1. 도서 등록
# 2. 전체 도서 보기
# 3. 도서 검색
# 4. 도서 삭제
# 5. 도서 가격 수정
# 6. 파일 저장
# 7. 종료
# 메뉴 선택 (1~7): 2
#
# 전체 도서 목록:
# 제목: 파이썬 |  저자: 윤아 |  가격: 3000원