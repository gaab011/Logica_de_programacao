#REAJUSTE SALARIAL
# Essa atividade tem como objetivo calcular aumentos
# percentuais.
salario = float(input("Salário atual: " ))
percentual = float(input("Reajuste: (%): "))

aumento = salario * percentual / 100
novo_salario = salario + aumento
# Cálculo aritmético para o reajuste

print(f"Aumento: R$ {aumento:.2f}")
print(f"Novo salário: R$ {novo_salario:.2f}")
# Após informar os dados será exibido o percentual
# de ajuste salárial.