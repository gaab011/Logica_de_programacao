# SISTEMA DE APROVAÇÃO ESCOLAR
# Essa atividade tem como objetivo utilizar estruturas
# condicionais encadeadas e operadores lógicos.
media = float(input("Média: "))
frequencia = float(input("Frequencia: "))

if not (0 <=media <= 10 and 0 <= frequencia <= 100):
    print("Dados inválidos")
elif frequencia < 75:
    print("Reprovado por frequencia")
elif media > 7:
    print("Aprovado")
elif media >= 5:
    print("Recuperação")
else:
    print("Reprovado por nota")
