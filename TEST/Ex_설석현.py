# youn1223@daum.net

# 1:50까지 1번만 제출

import os

class Movie :
    def __init__(self, name,director ,grade):
        self.name = name
        self.director = director
        self.grade = grade


class MovieManager:
    def __init__(self):
        self.movies = []

    def add_movie(self, name, director, grade):
        movie = Movie(name,director,grade)
        self.movies.append(movie)
        print("영화가 등록되었습니다.")

    def show_all_movie(self):
        if not self.movies:
            print("등록된 영화가 없습니다.")
        else:
            for movie in self.movies:
                print(f"영화명: {movie.name} | 감독: {movie.director} | 영화등급: {movie.grade}")


    def search_movie(self, director):
        flag = False
        print(f'{director} 검색 결과:')
        for movie in self.movies:
            if director in movie.director:
                print(f"영화명: {movie.name} | 감독: {movie.director} | 영화등급: {movie.grade}")
                flag = True
        if not flag:
            print(f"'{director}'에 해당하는 영화를 찾을 수 없습니다.")

    def delete_movie(self, name):
        flag = False
        for movie in self.movies:
            if movie.name == name:
                self.movies.remove(movie)
                print(f"'{movie.name}'영화가 삭제되었습니다.")
                flag = True
        if not flag:
            print(f"'{name}'영화를 찾을 수 없습니다.")

    def update_movie(self,name,grade):
        flag = False
        for movie in self.movies:
            if movie.name == name:
                movie.grade = grade
                print(f"'{movie.name}'영화등급이 수정되었습니다.")
                flag = True
        if not flag:
            print(f"'{name}'영화를 찾을 수 없습니다.")

    def save_file(self):
        with open('movies.txt', 'w',encoding='utf-8') as fw:
            for movie in self.movies:
                fw.write(f'{movie.name},{movie.director},{movie.grade}\n')
            print("텍스트 파일로 저장되었습니다.")

    def load_file(self):
        if not os.path.exists("movies.txt"):
            print("저장된 파일이 없습니다. 새로 시작합니다.")
            return
        with open('movies.txt','r',encoding='utf-8') as fr:
            for line in fr:
                line = line.strip()
                name,director,grade =line.split(',')
                movie = Movie(name, director, grade)
                self.movies.append(movie)
                print("파일에서 데이터가 불러와졌습니다.")

mm = MovieManager()
mm.load_file()
while True:
    print("1. 영화 등록")
    print("2. 전체 영화 보기")
    print("3. 영화 검색")
    print("4. 영화 삭제")
    print("5. 영화 등급 수정")
    print("6. 파일 저장")
    print("7. 종료")
    choice = input("메뉴 선택 (1~7): ")
    if choice == '1':
        name = input("영화명: ")
        director = input("감독: ")
        while True:
            grade = input("영화등급-숫자1자리또는 2자리(예: 7, 15) : ")
            try:
                grade = int(grade)
            except ValueError:
                print("영화등급은 숫자만 입력 가능합니다.")
            else:
                mm.add_movie(name, director, grade)
                break
    elif choice == '2':
        mm.show_all_movie()
    elif choice == '3':
        director = input("검색할 감독명 키워드: ")
        mm.search_movie(director)
    elif choice == '4':
        name = input('삭제할 영화명: ')
        mm.delete_movie(name)
    elif choice == '5':
        name = input("수정할 영화명: ")
        grade = input("새 영화등급-숫자1자리또는 2자리(예: 7, 15): ")
        mm.update_movie(name,grade)
    elif choice == '6':
        mm.save_file()
    elif choice == '7':
        print("프로그램 종료")
        break
    else:
        print("올바른 메뉴 번호를 입력하세요.")


