#IDENTIFICANDO TIPOS
# Essa atividade tem como objetivo utilizar a função type()
nome = input("Digite o seu nome:")
idade = int(input("Digite sua idade:"))
altura = float(input("Digite sua altura:"))
# Nesses campos o usuário digita os seus dados

# Em seguida será exposto ao usuário a tipagem dos dados informados
print("-"*40)
print("\nVALORES INFORMADOS\n")
print("-"*40)
print(nome, type(nome))
print(idade, type(idade))
print(altura, type(altura))
