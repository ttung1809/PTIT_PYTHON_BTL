from core.library_item import LibraryItem
from core.book import Book
from core.student import Student
from utils.validate import (
    input_empty_string,
    input_valid_number
)

class Library(LibraryItem):
    def __init__(self):
        self.books = [
            Book("B01","Python Basic","Nguyễn Văn A",10),
            Book("B02","OOP Python","Trần Văn B",5)
        ]
        self.students = [
            Student("S01","Phung Thanh Tung","CNTT1"),
            Student("S02","Tran Quoc Tuan","CNTT6")
        ]
        
    def show_info(self):
        print(self.books)
        print(self.students)

    def is_duplicate_id(self,book_id):
        for book in self.books:
            if book.id.strip().upper() == book_id.strip().upper():
                print(f"ID: {book_id} is already existed in system!")
                return True
        return False
    def is_duplicate_id_student(self,student_id):
        for student in self.students:
            if student.id.strip().upper() == student_id.strip().upper():
                print(f"ID: {student_id} is already existed in system!")
                return True
        return False

    def add_book(self):
        while True:
            book_id = input_empty_string("Type ID: ")
            if self.is_duplicate_id(book_id):
                continue
            break
        self.title = input_empty_string("Type bookn name: ")
        self.author = input_empty_string("Type author name: ")
        self.quantity = input_valid_number("Type quantity of book: ")

        new_book = Book(book_id,self.title,self.author,self.quantity)
        self.books.append(new_book)
        
        print("Add new book success!")

    def show_book(self):
        if len(self.books) == 0:
            print("List Book is empty!")
            return
        print(f"{'ID':<15} | {'Title':<25} | {'Author':<25} | {'Quantity':<15} ")
        
        print("-"*100)
        for book in self.books:
            book.show_info()
        print("-"*100)

    def find_book(self):
        found = False
        id_input = input_empty_string("Type ID: ")
        for book in self.books:
            if id_input.strip().upper() in book.id.strip().upper():
                book.show_info()
                found = True
        if not found:
            print(f"Can't find id : {id_input}")
    
    def delete_book(self):
        id_input = input_empty_string("Type ID: ")
        for book in self.books:
            if id_input.strip().upper() == book.id.strip().upper():
                self.books.remove(book)
                print(f"Delete ID {id_input} success!")
                return
        print(f"Can't find id {id_input}!")


    def add_student(self):
        while True:
            student_id = input_empty_string("Type ID: ")
            if self.is_duplicate_id_student(student_id):
                continue
            break
        new_student_name = input_empty_string("Type student name: ")
        new_class_name = input_empty_string("Type class name: ")
        new_student = Student(student_id,new_student_name,new_class_name)
        
        self.students.append(new_student)
        
        print("Add new student success!")

    def show_student(self):
        if len(self.students) == 0:
            print("List students is empty!")
            return
        print(f"{'ID':<15} | {'Name':<25} | {'Class_name':<25} ")
        
        print("-"*100)
        for student in self.students:
            student.show_info()
        print("-"*100)

    def find_student(self):
        found = False
        id_input = input_empty_string("Type ID: ")
        for student in self.students:
            if id_input.strip().upper() in student.id.strip().upper():
                student.show_info()
                found = True
        if not found:
            print(f"Can't find id : {id_input}")
    
    def delete_student(self):
        id_input = input_empty_string("Type ID: ")
        for student in self.students:
            if id_input.strip().upper() == student.id.strip().upper():
                self.students.remove(student)
                print(f"Delete ID {id_input} success!")
                return
        print(f"Can't find id {id_input}!")
    
    def borrow_book(self):
        id_input = input_empty_string("Type ID: ")
        for book in self.books:
            if id_input.strip().upper() in book.id.strip().upper():
                if(book.borrow_book()):
                    print("Borrow Success!")
                    return
                else:
                    print("Borrow Failed!")
                    return
        print(f"Can't find id {id_input}!")

    def return_book(self):
        id_input = input_empty_string("Type ID: ")
        for book in self.books:
            if id_input.strip().upper() in book.id.strip().upper():
                book.return_book()
                return
        print(f"Can't find id {id_input}!")
    