# SISTEMA DE ESTACIONAMENTO
# Essa atividade tem como objetivo aplicar condições em
# regras de cobrança.
horas = int(input("Horas inteiras: "))

if horas <= 0:
    print("Tempo inválido")

else:
    if horas == 1:
        total = 8

    elif horas <= 4:
        total = 8

    else:
        
