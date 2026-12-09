# PORCENTAGEM
valor = float(input("Digite um valor:"))
porcentagem = float(input("Digite um valor %:"))
# Os valores de porcentagem são float
# A baixo o cálculo da operação
calcular = valor * porcentagem/100

# Após preencher os dados solicitados o resultado será exibido
print("-"*40)
print("CALCULO DE PORCENTAGEM")
print("-"*40)
print(f"Valor da compra: R$ {valor:.2f}")
print(f"Porcentagem:  {porcentagem:.2f}")
print(f"Valor da multa:  {calcular:.2f}")