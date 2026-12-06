class LojaError(Exception):
    """Erro base de tudo o que pode dar errado na loja."""
    pass


class SemLicencaError(LojaError):
    def __init__(self, titulo):
        super().__init__(f"Sem licenças disponíveis de {titulo}.")
        self.titulo = titulo


class DescontoInvalidoError(LojaError):
    def __init__(self, valor, maximo):
        super().__init__(
            f"Desconto de {valor:.0%} fora do permitido (0% a {maximo:.0%})."
        )
        self.valor = valor
        self.maximo = maximo


class TextoInvalidoError(LojaError):
    def __init__(self, texto):
        super().__init__(f"Texto inválido: {texto!r}")
        self.texto = texto