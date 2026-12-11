#CONTROLE DE MOVIMENTAÇÕES FINANCEIRAS
# Essa atividade tem como objetivo utilizar operadores de
# atribuição composta.
saldo = float(input("Saldo inicial: "))
deposito = float(input("Depósito: "))
saque = float(input("Saque: "))
# Nesse campo o usuário preenche os dados de 
# movimentações financeiras

saldo += deposito
saldo -= saque
# Cálculo aritmético para descobrir o saldo final

print(f"Saldo final: R$ {saldo:.2f}")
# Após preencher todos os dados será exibido o valor do 
# saldo final. 