from erros import SemLicencaError, DescontoInvalidoError, TextoInvalidoError


class Jogo:
    DESCONTO_MAXIMO = 0.50
    total_jogos = 0

    def __init__(self, titulo, preco, licencas=0):
        self.titulo = titulo
        self.preco = preco
        if licencas < 0:
            raise ValueError("A quantidade de licenças não pode ser negativa.")
        self.__licencas = licencas
        self.__desconto = 0.0
        Jogo.total_jogos += 1

    @staticmethod
    def preco_valido(valor):
        return valor > 0

    @property
    def titulo(self):
        return self.__titulo

    @titulo.setter
    def titulo(self, novo_titulo):
        if not isinstance(novo_titulo, str) or not novo_titulo.strip():
            raise ValueError("O título do jogo não pode ser vazio.")
        self.__titulo = novo_titulo.strip()

    @property
    def preco(self):
        return self.__preco

    @preco.setter
    def preco(self, novo_preco):
        if not Jogo.preco_valido(novo_preco):
            raise ValueError("Preço inválido: deve ser maior que zero.")
        self.__preco = float(novo_preco)

    @property
    def licencas(self):
        return self.__licencas

    @property
    def desconto(self):
        return self.__desconto

    @desconto.setter
    def desconto(self, novo_desconto):
        if novo_desconto < 0 or novo_desconto > Jogo.DESCONTO_MAXIMO:
            raise DescontoInvalidoError(novo_desconto, Jogo.DESCONTO_MAXIMO)
        self.__desconto = float(novo_desconto)

    @property
    def preco_final(self):
        return self.__preco * (1 - self.__desconto)

    def __tem_licenca(self):
        return self.__licencas > 0

    def repor(self, quantidade):
        if quantidade <= 0:
            raise ValueError("A quantidade para reposição deve ser positiva.")
        self.__licencas += quantidade

    def vender(self):
        if not self.__tem_licenca():
            raise SemLicencaError(self.titulo)
        self.__licencas -= 1
        return self.preco_final

    def exibir(self):
        print(f"{self.titulo} - R$ {self.preco_final:.2f} ({self.__licencas} licenças)")

    @classmethod
    def de_texto(cls, texto):
        partes = texto.split(";")
        if len(partes) != 3:
            raise TextoInvalidoError(texto)
        titulo, preco, licencas = partes
        try:
            return cls(titulo, float(preco), int(licencas))
        except ValueError:
            raise TextoInvalidoError(texto)