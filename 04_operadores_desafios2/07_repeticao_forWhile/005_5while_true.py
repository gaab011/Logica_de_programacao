# REPETIÇÃO WHILE TRUE
while True:
    print("Dentro do laço")
     # Enquanto for verdadeiro(True) o laço vai se repetir
    
    opcao = int(input("Digite um código:(1,2,3,0) "))
    if opcao == 1:
        print(f"Voce digitou a opção {opcao}")
    elif opcao == 2:
        print(f"Voce digitou a opção {opcao}")

    elif opcao == 3:
        print(f"Voce digitou a opção {opcao}")

    elif opcao == 0:
        sair = input("Deseja realmente sair? s/n ")
        if(sair =="s"):
         print(f"Voce digitou a opção {opcao}")
         print(f"{opcao} sistema interrompido!")
        break
    else:
        print(f"Voce digitou a opção {opcao}")
        print(f"Opção inválida")


    print("Dentro do laço")