# CADASTRO DE ALUNOS 
# Essa atividade tem como objetivo adicionar elementos 
# utilizando append() e estruturas de repetição.
alunos = []

for i in range(3):

    nome = input(f"Aluno {i + 1}:")
    print("-"*40)
    alunos.append(nome)

    for aluno in alunos:
        print("-"*40)
        print(aluno)
        print("\n")
print("-"*40)