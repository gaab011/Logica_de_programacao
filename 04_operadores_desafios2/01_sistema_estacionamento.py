#SISTEMA DE COBRANÇA DE ESTACIONAMENTO
# Esse desafio tem como objetivo desenvolver um
# programa para calcular cobranças de estacionamento.
print("="*40)
print("SISTEMA DE COBRANÇA - ESTACIONAMENTO")
print("="*40)
valor_hora = 8
taxa_fixa = 5

horas = float(input("Horas utilizadas: "))

horas_utilizadas = horas * valor_hora
valor_total = horas_utilizadas + taxa_fixa 

print(f"Valor das horas: R$ {horas_utilizadas:.2f} ")
print(f"Taxa fixa: R$ {taxa_fixa:.2f}")
print("-"*40)
print(f"\nValor total: R$ {valor_total:.2f}")
print("-"*40)