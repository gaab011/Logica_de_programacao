#SISTEMA DE GERENCIAMENTO DE ESTOQUE 
# Essa atividade tem como objetivo integrar os
# conhecimentos adquiridos ao projeto integrador do
# curso.
produto = input("Produto: ")
estoque = int(input("Estoque inicial: "))
entrada = int(input("Entrada: "))
saida = int(input("Saída por venda: "))
custo = float(input("Custo unitário: "))
preco = float(input("Preço de venda: "))
# Nesse campo o usuário preenche os dados do
# produto, entrada, saída e custos.

estoque += entrada
estoque -= saida
# Base de cálculo

receita = saida * preco 
lucro_bruto = saida * (preco - custo)
valor_estoque = estoque * custo
# Cálculo aritmético dos custos

print(f"Produto: {produto}")
print(f"Estoque final: {estoque}")
print(f"Receita: R$ {receita:.2f}")
print(f"Lucro bruto: R$ {lucro_bruto:.2f}")
print(f"Estoque a custo: R$ {valor_estoque:2f}")
# Após preencher os dados o resultados dos cálculos
# serão exibidos separadamente em suas categorias.