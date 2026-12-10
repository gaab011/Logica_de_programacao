#SISTEMA DE VENDAS
# Essa atividade tem como objetivo aplicar porcentagens em
# operações comerciais.
produto = input("Produto: ")
preco = float(input("Preço unitário: "))
quantidade = int(input("Quantidade: "))
percentual = float(input("Desconto (%):"))
# Nesses campos o usuário preenche os dados
# para iniciar os cálculos

subtotal = preco * quantidade
desconto = subtotal * percentual / 100
total = subtotal - desconto
# Variáveis para cálcular os dados 

print(f"Produto: {produto}")
print(f"Subtotal: R$ {subtotal:.2f}")
print(f"Desconto: R$ {desconto:2f}")
print(f"Total: R$ {total:.2f}")
# Após informar os dados serão feitos os cálculos
# aritiméticos.