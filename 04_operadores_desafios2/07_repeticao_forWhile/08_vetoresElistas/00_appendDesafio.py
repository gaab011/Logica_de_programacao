produto = [
    "Shampoo",
    "Condicionador"
]
preco = [
    20.00,
    24.00
]
estoque = [
    36,
    28
]

while True:
    pos = input("Digite o nome do produto: ")
    val = float(input("Digite o valor: "))
    qtd = int(input("Digite a quantidade: "))

    produto.append(pos)
    preco.append(val)
    estoque.append(qtd)
    
    for i in range(len(produto)):
        n = i+1
        print(f"{n}.{produto[i]}")
        print(f"{n}Valor: R$ {preco:.2f[i]}")
        print(f"{n}Estoque: {estoque:.2f[i]}")
        print("\n")
        total_estoque = [i]*preco[i]
        print(f"TOTAL EM ESTOQUE: R$ {total_estoque:.2f[i]} ")

    else:
        print("Opção inválida")
