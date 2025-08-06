class Motorista:
    def __init__(self, nome, cnh):
        self.__nome = nome
        self.__cnh = cnh

    @property
    def nome(self):
        return self.__nome
    
    @nome.setter
    def nome(self, nome):
        self.__nome = nome

    @property
    def cnh(self):
        return self.__cnh
    
    @cnh.setter
    def cnh(self, cnh):
        self.__cnh = cnh
        