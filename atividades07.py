#CONVERSÃO DE MEDIDAS 
# Esse sistema tem como objetivo trabalhar com float e cálculos simples
metros = float(input("Digite a medida em metros:"))
# O usiário digita nesse campo a medida a ser convertida
centimetros = metros * 100
milimetros = metros * 1000

# Logo após informar a medida o cáculo de conversão será feito
print("="*40)
print("\nCONVERSÃO\n")
print("="*40)
# A baixo será exposto ao usuário as conversões
print("\nMetros:", metros)
print("Centímetros:", centimetros)
print("Milímetros:", milimetros)
