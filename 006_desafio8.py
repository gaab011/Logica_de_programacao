#CONTROLE DE FATURAMENTO
# Essa atividade tem como objetivo desenolver um programa
# para análise simplificada do resultado empresarial.
receita = float(input("Faturamento positivo: "))
custos = float(input("Custos: "))
despesas = float(input("Despesas: "))
# Nesse campo o usuário preenche os dados de faturamento,
# custos e despesas da empresa.

lucro = receita - custos - despesas 
# Base de cálculo 
margem = lucro / receita * 100
# Cálculo aritmético 

print(f"Resultado: R$ {lucro:2f}")
print(f"Margem: {margem:.2f}%")

# Após informar os dados o resulado da margem de lucros 
# será exibido no monitor.