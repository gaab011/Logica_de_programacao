#SALÁRIO COM BONUS
# Esse sistema tem como objetivo cálcular o bonus 
nome = input("Digite o nome do funcionário:")
salario = float(input("Digite o salário base:"))
bonus = float(input("Digite o bonus:"))

# Após o usuário digitar os dados o cálculo será feito
total = salario + bonus
print('-'*40)
print("\nDADOS DO FUNCIONARIO")
print("-"*40)
print("Nome:", nome)
print("Salário:", salario)
print("Bonus:", bonus)
print("Salário total: R$", total)

