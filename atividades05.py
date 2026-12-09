#PRODUTO COM DESCONTO
#O objetivo desse sistema é cálcular desconto percentual
produto = input("Digite o nome do produto:")
preco = float(input("Digite o preço do produto:"))
desconto = float(input("Digite o desconto: (%)"))

valor_desconto = preco * desconto / 100
total = preco - valor_desconto
#cálculo para descobrir a porcentagem de desconto
print("-"*40)
print("\nRESUMO DA COMPRA")
print("-"*40)
print("Produto:", produto)
print("Preço original: R$", preco)
print("Desconto: R$", valor_desconto)
print("\nPreço final: R$", total)
