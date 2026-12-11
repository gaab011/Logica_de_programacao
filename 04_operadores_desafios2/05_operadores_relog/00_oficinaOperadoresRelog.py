# Operadores - true or false
# Essa oficina tem como objetivo aplicar os valores
# lógicos de verdadeiro(true) ou falso(false). 
print("-"*40)
v1 = int(input("Digite valor 1: "))
v2 = int(input("Digite o valor 2: "))
print("-"*40)

res1 = v1 == v2 # igual a 
res2 = v1 != v2 # diferente de 
res3 = v1 > v2 # maior que 
res4 = v1 < v2  # menor que
res5 = v1 >= v2 # maior ou igual a 
res6 = v1 <= v2 # menor o igual a 

print("-"*40)
print("\n")
print(f"{v1} é igual a {v2}?: {res1}")
print("\n")
print(f"{v1} é diferente de {v2}?: {res2}")
print("\n")
print(f"{v1} é maior que {v2}?: {res3}")
print("\n")
print(f"{v1} é menor que {v2}?: {res4}")
print("\n")
print(f"{v1} é maior ou igual a {v2}?: {res5}")
print("\n")
print(f"{v1} é menor ou igual a {v2}?: {res6}")
print("\n")
print("-"*40)