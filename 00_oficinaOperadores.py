# OPERADORES 
linhas = "="*40
cabecalho = linhas + "\nCONTROLE DE ESTOQUE\n" + linhas 
produto = "\nComputador I8 18gb Ram, SSD 550gb"
valor = 1890.90
quantidade = 3

exibir = cabecalho + produto 
valortotal = valor * quantidade 

print(exibir)
print(f"valor:R$ {valor:.2f}")
print(f"quantidade: {quantidade}")
print(f"valor total:R$ {valortotal:.2f}")
