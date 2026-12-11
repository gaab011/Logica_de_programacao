# PESQUISA
print("-"*40)
frase = "Era uma vez uma rã ranzinza e o sapo perneta"
print("-"*40)
pesquisa = input("Digite uma pesquisa: ")
result1 = frase.find (pesquisa)
result2 = pesquisa in frase 
print("\n")
print(f"Frase {frase}")
print(f"Encontrou ({pesquisa}) na frase?: {result1}")
print(f"Encontrou ({pesquisa}) na frase?: {result2}")