#COMISSÃO DE VENDEDORES
# essa atividade tem como objetivo utilizar constantes,
# multiplicação, divisão e adição em cálculos de remuneração.
nome = input("Vendedor: ")
salario = float(input("Salário fixo: "))
vendas = float(input("Total de vendas: "))
# Nesse campo o usuário preenche os dados do
# funcionário, o salário e comissão.

taxa_comissao = 5 

comissao = vendas * taxa_comissao / 100
remuneracao = salario + comissao
# Cálculo aritmético da comissão 

print(f"Vendedor: {nome}")
print(f"Comissão: R$ {comissao:.2f}")
print(f"Remuneração: R$ {remuneracao:.2f}")
# Após o preenchimento dos dados as informações da
# remuneração e a comissão do vendedor.