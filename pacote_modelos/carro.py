import pacote_interface_programa.interface_veiculo

class Carro(pacote_interface_programa.interface_veiculo.Veiculo):
    def calcular_custo_viagem(self, distancia):
        return distancia * 0.20
    