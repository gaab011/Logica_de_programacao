produto = [
    "Shampoo",
    "Condicionador",
    "sabonete"]
valores = [
    20,
    25,
    5
]
estoque = [
    15,
    20,
    36
]
t = len(produto)

while True:
    print("-"*40)
    pos = int(input("Digite um número: "))

    if pos < t and pos > -t:
     print(f"Produto: {produto[pos]}")
     print(f"Valor: R$ {valores[pos]}")
     print(f"Estoque: {estoque[pos]}")
     total = estoque[pos]*valores[pos]
     print(f"VALOR TOTAL EM ESTOQUE: R$ {total}")
     print("-"*40)

    else:
       print(f"Opção {pos} é inválida")


