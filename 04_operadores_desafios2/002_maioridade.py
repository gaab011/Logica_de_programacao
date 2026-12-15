# VERIFICAÇÃO DE MAIORIDADE
# Essa atividade tem como objetivo trabalhar com condições 
# altrnativas e validação de valores.
idade = int(input("Idade: "))

if idade < 0:
    print("Idade inválida")
elif idade >= 18:
    print("Maior de idade")
else:
    print("Menor de idade")