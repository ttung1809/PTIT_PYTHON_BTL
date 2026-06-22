from abc import ABC,abstractmethod
class LibraryItem(ABC):
    def __init__(self,id):
        self.__id = id
    @property
    def id(self):
        return self.__id
    
    @abstractmethod
    def show_info(self):
        pass