# MANIPULAÇÃO DE LISTAS 
# Essa atividade tem como objetivo adicionar, inserir,
# alterar e excluir elemnetos.
produtos = ["Mouse", "Monitor"]

produtos.append("Impressora")
produtos.insert(1, "Teclado")
produtos[0] = "Mouse USB"
produtos.remove("Monitor")

removido = produtos.pop()

print("Removido: ", removido)
print(produtos)

