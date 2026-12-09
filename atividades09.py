#FICHA DE CLIENTE
# Essa atividade tem como objetivo utilizar f-strings
nome = input("Nome do cliente:")
telefone = input("Telefone:")
email = input("Email:")
limite = float(input("Limite de crédito:"))
# Nesses campos o usuário informa os dados do cliente
# Após isso será exibida a ficha de dados do cliente

print("="*40)
print("\nFICHA DO CLIENTE\n")
print("="*40)
print(f"Nome: {nome}")
print(f"Telefone: {telefone}")
print(f"Email: {email}")
print(f"Limite: R$ {limite:.2f}")

# As informações serão exibidas pelo terminal 