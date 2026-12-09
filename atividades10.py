#SISTEMA DE ESTOQUE
# Essa atividade tem como objetivo aplicar entrada, processamento e saída
produto = input("Digite o nome do produto:")
estoque_inicial = int(input("Digite o estoque inicial:"))
entrada = int(input("Digite a quantidade recebida:"))
saida = int(input("Digite a quantidade vendida:"))

# A seguir o cálculo que será realizado para obter o estoque final
estoque_final = estoque_inicial = entrada - saida

# Nesses campos o usuário informa os dados referentes ao produto
# Será exposto em seguida a moviemntação de estoque

print("-"*40)
print("\nMOVIMENTÇÃO DE ESTOQUE\n")
print('-'*40)
print("Produto:", produto)
print("Estoque inicial:", estoque_inicial)
print("Entrada:", entrada)
print("Saída:", saida)
print("Estoque final:", estoque_final)

# Última atividade do segundo dia do curso