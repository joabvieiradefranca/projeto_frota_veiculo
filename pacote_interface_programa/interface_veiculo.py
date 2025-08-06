from abc import ABC, abstractmethod

class Veiculo(ABC):
    def __ini__(self, placa):
        self.__placa = placa
        self._motorista = None

    @property
    def placa(self):
        return self.__placa

    @placa.setter
    def placa(self, nova_placa):
        self.__placa = nova_placa

    @property
    def motorista(self):
        return self._motorista
    
    @motorista.setter
    def motorista(self, novo_motorista):
        self._motorista = novo_motorista

    def atribuir_motorista(self, motorista):
        self._motorista = motorista

    @abstractmethod
    def calcular_custo_viagem(self, distancia):
        pass
    