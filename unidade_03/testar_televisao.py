# Atividade: Metodos (Aula 03) - Teste da Questao 1

from televisao import Televisao

# Criacao de tres televisores de marcas diferentes em uma lista
tv1 = Televisao("Samsung", 43)
tv2 = Televisao("LG", 50)
tv3 = Televisao("Philco", 32)

televisores = [tv1, tv2, tv3]

# Ligando os dois primeiros televisores e deixando o terceiro desligado
tv1.ligar()
tv2.ligar()

# Aplicando operacoes de canal e volume usando exclusivamente os metodos
tv1.trocar_canal(5)
tv1.aumentar_volume(15)  # Volume vai de 10 para 25

tv2.trocar_canal(12)
tv2.aumentar_volume(60)  # Volume vai de 10 para 70

# Testando tres operacoes invalidas e exibindo mensagem explicativa
resultado_op1 = tv3.trocar_canal(10)
if not resultado_op1:
    print(
        f"Trocar canal com a TV desligada: {resultado_op1} "
        "(Operação não realizada: a televisão está desligada)."
    )

resultado_op2 = tv1.ligar()
if not resultado_op2:
    print(
        f"Ligar de novo a TV 1: {resultado_op2} "
        "(Operação não realizada: a televisão já está ligada)."
    )

resultado_op3 = tv2.trocar_canal(150)
if not resultado_op3:
    print(
        f"Canal 150 na TV 2: {resultado_op3} "
        "(Operação não realizada: o canal deve estar entre 1 e 100)."
    )

print()
# Percorrendo a lista com laco for e imprimindo cada televisor via __str__
for tv in televisores:
    print(tv)