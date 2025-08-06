
class Viagem:
    contador_viagens = 0

    def __init__(self, veiculo, distancia):
        if veiculo.motorista is None:
            raise MotoristaNaoAtribuidoException("Veículo não atribuído!")
        
        self.veiculo = veiculo
        self.distancia = distancia
        self.custo = veiculo.calcular_custo_viagem(distancia)

        viagem.contador_viagens += 1


    def __str__(self):
        return f"Placa: {self.veiculo.placa} | Motorista: {self.veiculo.motorista.nome} | Distância: {self.distancia}km | Custo R$:{self.custo:.2f}"