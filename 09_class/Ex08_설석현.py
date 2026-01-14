class Book:
    def __init__(self,title,isbn):
        self.title = title
        self.isbn = isbn

class PagerBook(Book):
    def __init__(self,title,isbn,shelf):
        super().__init__(title,isbn)
        self.shelf = shelf

    def show(self):
        print("종이책 : %s %s %s" % (self.title , self.isbn , self.shelf))

class EBook(Book):
    def __init__(self,title,isbn,file_type):
        super().__init__(title,isbn)
        self.file_type = file_type

    def show(self):
        print("Ebook : %s %s %s" % (self.title , self.isbn , self.file_type))

class Library:
    def __init__(self,name):
        self.name = name
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def show_all_books(self):
        print(f"{self.name  }도서관에 전체 책 정보 출력")
        for book in self.books:
            book.show()

library = Library("메타빌드 도서관")
p1 = PagerBook("어린 왕자","978-89-329-1724-5","808-생-12 (문학 서가)")
library.add_book(p1)
p2 = PagerBook("자바 프로그래밍 입문","979-11-6224-188-2","808-생-12 (문학 서가)")
library.add_book(p2)
p3 = PagerBook("맛있는 한식 레시피 100","978-89-6588-321-0","808-생-12 (문학 서가)")
library.add_book(p3)
e1=EBook("인공지능 시대의 철학","978-89-546-8123-4","PDF")
library.add_book(e1)
e2=EBook("달러구트 꿈 백화점","979-11-91043-29-7","EPUB")
library.add_book(e2)
e3=EBook("경제 트렌드 2026","978-89-01-26543-1","MOBI")
library.add_book(e3)

library.show_all_books()