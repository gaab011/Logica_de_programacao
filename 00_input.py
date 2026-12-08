#IMPUT 
# POR PADRÃO TODO INPUT É UMA STRING
nome = input("Digite seu nome:")
print(f"Seja bem vindo(a) {nome}!")

#CONVERTENDO INPUT
# INT(INPUT("..."))
# FLOAT(INPUT("..."))

valor1 = float(input("Digite o valor do produto:")) # use float para identificar números de ponto
quantidade = int(input("Digite a quantidade:")) # use int para identificar números inteiros
total = valor1 * quantidade 
print(f"Total={total:.2f}")
