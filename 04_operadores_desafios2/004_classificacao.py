# CLASSIFICAÇÃO DE NÚMEROS
# Essa atividade tem como objetivo diferenciar condições
# encadeadas independentes.
numero = int(input("Números inteiros: "))

if numero > 0:
    print("Positivo")
elif numero < 0:
    print("Negativo")
else:
    print("Zero")
    if numero % 2 == 0:
        print("Par")

    else:
        print("Ímpar")