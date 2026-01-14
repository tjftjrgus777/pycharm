import os

class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price


class BookManager:
    def __init__(self):
        self.books = []  # Book 객체들이 들어가는 리스트

    def add_book(self, title, author, price):
        new_book = Book(title, author, price)
        self.books.append(new_book)
        print("책이 등록되었습니다.")

    def show_all(self):
        if not self.books:
            print("등록된 도서가 없습니다.")
            return

        print("\n전체 도서 목록:")
        for book in self.books:
            print(f"제목: {book.title} | 저자: {book.author} | 가격: {int(book.price)}원")

    def find_book(self, keyword):
        found = False
        print(f"\n '{keyword}' 검색 결과:")
        for book in self.books:
            if keyword in book.title:
                print(f"제목: {book.title} | 저자: {book.author} | 가격: {int(book.price)}원")
                found = True

        if not found:
            print(f"'{keyword}'에 해당하는 도서를 찾을 수 없습니다.")

    def delete_book(self, title):
        for i in range(len(self.books)):
            if self.books[i].title == title:
                del self.books[i]
                print(f"'{title}' 도서가 삭제되었습니다.")
                return
        print(f"'{title}' 도서를 찾을 수 없습니다.")

    def update_price(self, title):
        for book in self.books:
            if book.title == title:
                while True:
                    price = input("가격 (숫자만): ")
                    try:
                        price = float(price)
                    except ValueError:
                        print("가격은 숫자로 입력해야 합니다.")
                    else:
                        book.price = float(price)
                        print(f"'{title}'의 가격이 수정되었습니다.")
                        break
                return
        print(f"'{title}' 도서를 찾을 수 없습니다.")

    def save_to_file(self, filename):
        with open(filename, 'w', encoding='utf-8') as f:
            for book in self.books:
                f.write(f"제목: {book.title} | 저자: {book.author} | 가격: {book.price}\n")
        print(" 텍스트 파일로 저장되었습니다.")

    def load_from_file(self, filename):
        if not os.path.exists(filename):
            print("저장된 파일이 없습니다. 새로 시작합니다.")
            return

        with open(filename, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                print(line)
                if line:
                    parts = line.split(' | ')
                    title = parts[0].split(': ')[1]
                    author = parts[1].split(': ')[1]
                    price = float(parts[2].split(': ')[1])
                    self.books.append(Book(title, author, price))
        print("텍스트 파일에서 데이터가 불러왔습니다.=>사전에 넣고 시작하기")


def main():
    bm = BookManager()
    bm.load_from_file("books.txt")

    while True:
        print("\n[도서 관리 시스템]")
        print("1. 도서 등록")
        print("2. 전체 도서 보기")
        print("3. 도서 검색")
        print("4. 도서 삭제")
        print("5. 도서 가격 수정")
        print("6. 파일 저장")
        print("7. 종료")

        choice = input("메뉴 선택 (1~7): ")

        if choice == '1':
            while True:
                try:
                    title = input("도서 제목: ")
                    if len(title) >= 5:
                        raise Exception
                except Exception:
                    print(("도서 제목 5글자 미만 입력 가능"))
                else:
                    break
            author = input("저자: ")

            while True:
                price = input("가격 (숫자만): ")
                try:
                    price = float(price)
                except ValueError:
                    print("가격은 숫자로 입력해야 합니다.")
                else:
                    break

            bm.add_book(title, author, price)

        elif choice == '2':
            bm.show_all()

        elif choice == '3':
            keyword = input("검색할 도서 제목 키워드: ")
            bm.find_book(keyword)

        elif choice == '4':
            title = input("삭제할 도서 제목: ")
            bm.delete_book(title)

        elif choice == '5':
            title = input("수정할 도서 제목: ")
            bm.update_price(title)

        elif choice == '6':
            bm.save_to_file("books.txt")

        elif choice == '7':
            print("프로그램 종료")
            break

        else:
            print("올바른 메뉴 번호를 입력하세요.")

main()