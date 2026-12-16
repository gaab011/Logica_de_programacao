nomes = [
    "Maria",
    "Paulo",
    "José"
]
idade = [
    45,
    20,
    64
]
print("-"*40)
n = input("Digite um nome: ")
print("-"*40)
id = int(input("Digite a idade: "))
print("\n")
nomes.append(n)
idade.append(id)


for i in range(len(nomes)):
    ordem = i + 1
    print("-"*40)
    print(f"{ordem}Nome: {nomes[i]}")
    print(f"{ordem}Idade: {idade[i]}")
    print("\n")
print("-"*40)
