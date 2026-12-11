# OPERADORES LÓGICOS - AND, OR, NOT, NOT OR
v1 = float(input("Valor da venda realizada: "))
v2 = float(input("Valor da venda anterior: "))
meta = 1500

res1 = (v1>=meta) and (v2>=meta) # and duas verdadeiras
res2 = (v1>=meta) or (v2>=meta) # or pelo menos uma verdadeira
res3 = not (v1>=meta) # not negativa 
res4 = not (v2>=meta) # not negativa
res5 = not (v1<=meta) or (v2<=meta) # negativa

print(f"{v1} e {v2} são >= a {meta} ?: {res1}")
print(f"{v1} ou {v2} são >= a {meta} ?: {res2}")
print(f"{v1} não foi >= a {meta} ?: {res3}")
print(f"{v2} não foi >= a {1500} ?: {res4}")
print(f"{v1} ou {v2} não atingiram a meta de {meta} ?: {res5}")