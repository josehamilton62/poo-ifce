from erros import (
    LojaError,
    SemLicencaError,
    DescontoInvalidoError,
    TextoInvalidoError,
)
from loja import Jogo

hades = Jogo("Hades", 59.90, 2)
celeste = Jogo.de_texto("Celeste; 36.50;10")

# 1) vendas: except, else e finally
for tentativa in range(3):
    try:
        valor = hades.vender()
    except SemLicencaError as erro:
        print("Venda recusada:", erro)
    else:
        print(f"Vendido por R$ {valor:.2f}")
    finally:
        print(f"  Licenças de {hades.titulo}: {hades.licencas}")

# 2) desconto inválido
try:
    celeste.desconto = 0.9
except DescontoInvalidoError as erro:
    print("Desconto recusado:", erro)

# 3) cadastro a partir de texto
for texto in ["Stardew; abc;5", "Celeste", "Dave; 24.90;4"]:
    try:
        jogo = Jogo.de_texto(texto)
    except TextoInvalidoError as erro:
        print("Cadastro ignorado:", erro)
    else:
        jogo.exibir()

# 4) capturando qualquer erro da loja pela exceção base
try:
    hades.vender()
except LojaError as erro:
    print("Erro da loja:", type(erro).__name__)

print("Jogos cadastrados:", Jogo.total_jogos)