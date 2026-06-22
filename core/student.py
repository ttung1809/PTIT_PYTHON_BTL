from core.library_item import LibraryItem
class Person(LibraryItem):
    def __init__(self,id,name):
        super().__init__(id)
        self.__name = name    
    @property
    def  name(self):
        return self.__name  
        
class Student(Person):
    def __init__(self, id,name,class_name):
        super().__init__(id,name)
        self.__class_name = class_name

    @property
    def class_name(self):
        return self.__class_name
    
    def show_info(self):
        print(f"{self.id:<15} | {self.name:<25} | {self.__class_name:<25}")
