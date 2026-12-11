# MANIPULAÇÃO DE STRINGS
string = "gabrieledesousabatista@gmail.com"
contar = len(string) # len conta caracteres
posicaoini = string[0] # toda posição inicial é (0)
posicaofin = string[-1] # começa pelo último lado
partestring = string[0:3] # primeira a terceira posição
maiuscula = string.upper() # transforma em maiúsculo
minuscula = string.lower() # transforma em minúsculo

busca = input("Pesquisar na string por: ")
resultado = busca in string 

print(f"A string: {string} possuí {contar} letras.")
print(f"A letra inicial: {posicaoini}.")
print(f"A última letra: {posicaofin}")
print(f"As tres primeiras letras: {partestring}")
print(f"A busca por {busca} é: {resultado}")