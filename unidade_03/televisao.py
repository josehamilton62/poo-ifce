# Atividade: Metodos (Aula 03) - Questao 1


class Televisao:
    def __init__(self, marca, polegadas):
        self.marca = marca
        self.polegadas = polegadas
        self.ligada = False
        self.canal = 1
        self.volume = 10

    def ligar(self):
        if self.ligada:
            return False
        self.ligada = True
        return True

    def desligar(self):
        if not self.ligada:
            return False
        self.ligada = False
        return True

    def aumentar_volume(self, quantidade):
        if not self.ligada or quantidade <= 0 or self.volume >= 100:
            return False
        self.volume = min(100, self.volume + quantidade)
        return True

    def diminuir_volume(self, quantidade):
        if not self.ligada or quantidade <= 0 or self.volume <= 0:
            return False
        self.volume = max(0, self.volume - quantidade)
        return True

    def trocar_canal(self, canal):
        if not self.ligada:
            return False
        if 1 <= canal <= 100:
            self.canal = canal
            return True
        return False

    def __str__(self):
        if self.ligada:
            return (
                f'{self.marca} {self.polegadas}" | Ligada | '
                f"Canal {self.canal} | Volume {self.volume}"
            )
        return f'{self.marca} {self.polegadas}" | Desligada'