#ÁREA, PERIMETRO E DIAGONAL DE UM TERRENO
# Essa atividade tem como objetivo aplicar adição,
# multiplicação, parenteses e potenciação.
largura = float(input("Largura (m):"))
comprimento = float(input("Comprimento (m:)"))
# Nesse campo o usuário preenche os dados de largura
# e comprimento.

area = largura * comprimento
perimetro = 2 * (largura + comprimento)
diagonal = (largura + comprimento)
# Esses são os cálculos aritméticos de multiplicação,
# potenciação e adição.

print(f"Área: {area:.2f} m²")
print(f"Perímetro: {perimetro:.2f} m²")
print(f"Diagonal: {diagonal:.2f} m²")
# Após informar os dados será exibido o resultado do
# cálculo do terreno.
