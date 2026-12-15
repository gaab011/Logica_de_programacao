# CALCULADORA COM MENU DE OPERAÇÕES
# Essa atividade tem como objetivo utilizar estruturas 
# condicionais para selecionar operações matemáticas.
print("1 - Somar\n2 - subtrair\n3 - multiplicar\n4 - dividir")

opcao = input("Opção: ")

if opcao in ("1", "2", "3", "4"):
            a = float(input("Primeiro número: "))
            b = float(input("Segundo número: "))
            
            if opcao == "1":
                    print("Resultado:", a + b)
            elif opcao =="2":
                    print("Resultado:", a - b)
            elif opcao == "3":
                    print("Resultado:", a * b)
            elif b != 0:
                    print("Resultado:", a / b)
            else:
                    print("Divisão por zero não permitida")
else:
        print("Opção inválida")