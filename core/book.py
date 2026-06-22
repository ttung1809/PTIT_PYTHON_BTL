from core.library_item import LibraryItem
from utils.validate import input_empty_string

class Book(LibraryItem):
    def __init__(self,id,title,author,quantity):
        super().__init__(id)
        self.__title = title
        self.__author = author
        self.__quantity = quantity

    @property
    def title(self):
        return self.__title
    @property
    def author(self):
        return self.__author
    @property
    def quantity(self):
        return self.__quantity
    
    def show_info(self):
        print(f"{self.id:<15} | {self.title:<25} | {self.author:<25} | {self.quantity:<15}")
    
    def borrow_book(self):
        if self.__quantity > 0:
            self.__quantity -= 1
            return True
        return False

    def return_book(self):
        self.__quantity += 1