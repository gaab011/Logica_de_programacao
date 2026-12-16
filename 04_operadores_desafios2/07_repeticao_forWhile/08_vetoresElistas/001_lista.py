
nome = [
    "Paula Lins", # primeira posição (0)
      "João Paulo",  # segunda posição (1)
      "Carlos Eduardo" # terceira posição (2)
      ]
idade = [46,20,55]
profissao = [
    "Nutricionista",
             "Analista de dados",
             "Instrutor"
             ]
print(f"{nome}\n{idade}\n{profissao}")
t = len(nome)

while True:
    posicao = int(input("Digite um número: "))
    print("-"*40)
    print(f"Tamanho da lista: {t}")

    if posicao < t and posicao > -t:
     print(f"Nome: {nome[posicao]}")
     print(f"Idade: {idade[posicao]}")
     print(f"Profissão: {profissao[posicao]}")
     print(f"(linha)")

    else:
       print(f"Posição {posicao}, é inválida")
print("-"*40)
