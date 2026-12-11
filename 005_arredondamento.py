# ARREDONDAMENTO
vl = float(input("Digite um valor: "))
qtd = int(input("Digite a quantidade: ")) # A quantidade é valor inteiro int()

# Cálculo de arredondamento em Python
divisao = vl / qtd 

# Resultado da operação com duas formas de demonstração
print("-"*40)
print("RESULTADO DA OPERAÇÃO")
print("-"*40)
print(f"A divisão entre {vl} e qtd é: ")
print(f"Resultado com .2f: {divisao:.2f}")
print(f"Resultado com round: {round(divisao,2)}")