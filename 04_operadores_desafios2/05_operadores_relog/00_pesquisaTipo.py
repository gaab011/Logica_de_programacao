# PESQUISA TIPO
print("-"*40)
pesquisa = input("Digite uma senha: ")
print("-"*40)

res1 = pesquisa.isdigit()
res2 = pesquisa.isalpha()
res3 = pesquisa.isalnum and not (res1 or res2)

print("\n")
print(f"A senha {pesquisa} digitada.")
print("\n")
print(f"Possuí apenas números {res1}")
print(f"Possuí apenas letras {res2}")
print(f"Possuí letras e números {res3}")
print(f"\n")
print("-"*40)