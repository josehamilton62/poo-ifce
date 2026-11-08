# Arquivo: testar_aluno.py
# Disciplina: Programacao Orientada a Objetos - IFCE Campus Maranguape
# Aluno: Jose Hamilton Meneses Filho
# Atividade: Metodos (Aula 03) - Teste da Questao 2

from aluno import Aluno

# Criando tres alunos e guardando-os em uma lista
aluno1 = Aluno("Maria Silva", "2024001")
aluno2 = Aluno("João Souza", "2024002")
aluno3 = Aluno("Ana Lima", "2024003")

alunos = [aluno1, aluno2, aluno3]

# Adicionando notas e registrando faltas por meio dos metodos
# Maria Silva: notas 8.5 e 7.0 (media 7.75) e 2 faltas
aluno1.adicionar_nota(8.5)
aluno1.adicionar_nota(7.0)
for _ in range(2):
    aluno1.registrar_falta()

# Joao Souza: nota 5.5 (media 5.50) e 6 faltas
aluno2.adicionar_nota(5.5)
for _ in range(6):
    aluno2.registrar_falta()

# Ana Lima (aluno3) permanece sem notas e sem faltas

# Testando tres operacoes invalidas (nota 11, nota -2 e matricula vazia)
if not aluno1.adicionar_nota(11):
    print("Nota inválida: use um valor entre 0 e 10.")

if not aluno2.adicionar_nota(-2):
    print("Nota inválida: use um valor entre 0 e 10.")

if not aluno3.set_matricula("   "):
    print("Matrícula inválida: não pode ser vazia.")

print()
total_aulas = 40
maior_media_aluno = None

# Percorrendo a lista, imprimindo cada aluno e sua situacao para 40 aulas
for aluno in alunos:
    print(aluno)
    if aluno.verificar_aprovacao(total_aulas):
        print("Situação: aprovado\n")
    else:
        print("Situação: reprovado\n")

    if (
        maior_media_aluno is None
        or aluno.calcular_media() > maior_media_aluno.calcular_media()
    ):
        maior_media_aluno = aluno

if maior_media_aluno is not None:
    print(
        f"Maior média: {maior_media_aluno.nome} "
        f"({maior_media_aluno.calcular_media():.2f})"
    )