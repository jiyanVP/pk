from abc import ABC,abstractmethod
from importlib.resources import read_text


class Animals(ABC):
    @abstractmethod
    def harakatlanish(self):
        '''Hayvon qanday harakatlanishini aniqlaydi'''
        pass

    @abstractmethod
    def Oziqlanadi(self):
        '''Nima bilan oziqlanishini aniqlaydi'''
        pass

    @abstractmethod
    def sutemizuvchi(self):
        '''Sutemizuvhi ekanligini aniqlaydi'''
        pass

class sigir(Animals):
    def harakatlanish(self):
        return "yerda"

    def Oziqlanadi(self):
        return 'ot olan bilan'

    def sutemizuvchi(self):
        return 'sutemizuvchilar safiga kiradi'



