# DISTRIBUIÇÃO DE PRODUTOS EM CAIXAS
# essa atividade tem como objetivo utilizar operadores
# // e % em uma situação de logistica.
quantidade = int(input("Quantidade de produtos:"))
# Nesse campo o usuário informa a quantidade de itens

capacidade = 12
# Capacidade máxima 

# Cálculo das caixas e sobras 
caixas = quantidade // capacidade
sobras = quantidade % capacidade

print("Caixas completas:", caixas)
print("Produtos restantes:", sobras)
# Após informar todos os dados os resultados serão
# exibidos 