from core.show_menu import show_menu
from core.library import Library
from core.book import Book

library = Library()
# book = Book()

def main():
    while True:
        show_menu(            
            "LIBRARY MANAGEMENT",
            50,
            "=",
            "-",
            "Add Book",
            "View Books",
            "Search Book",
            "Delete Book",
            "Add Student",
            "View Students",
            "Search Student",
            "Delete Student",
            "Borrow Book",
            "Return Book",
            "Exit")
        try:
            choice = int(input("Input your choice: "))
        except ValueError:
            print("Not vailid choice!")
            continue
        match(choice):
            case 1:
                library.add_book()
            case 2:
                library.show_book()
            case 3:
                library.find_book()
            case 4:
                library.delete_book()
            case 5:
                library.add_student()
            case 6:
                library.show_student()
            case 7:
                library.find_student()
            case 8:
                library.delete_student()
            case 9:
                library.borrow_book()
            case 10:
                library.return_book()
            case 11:
                print("Exit program!")
                break
            case _:
                print("Invailid choice!")
if __name__ == "__main__":
    main()