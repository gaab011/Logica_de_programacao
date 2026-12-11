#SIMULAÇÃO DE PAGAMENTO A VISTA E PARCELADO
# Esse desafio tem como objetivo aplicar porcentagem,
# divisão e adição em uma situação comercial.
print("-"*40)
print("SIMULAÇÃO DE COMPRA")
print("-"*40)
print("\n")
desconto_avista = 10
taxa_parcelamento = 6

valor_compra = float(input("Valor da compra: "))
parcelas = int(input("Número positivo de parcelas: "))

valorcomprades = valor_compra - desconto_avista
valorcompratx = valor_compra * taxa_parcelamento / 100
valordaparcela = valorcompratx / parcelas 

print("-"*40)
print("SIMULAÇÃO A VISTA")
print("-"*40)
print(f"Valor da compra: R$ {valor_compra:.2f}")
print(f"Valor com desconto a vista: R$ {valorcomprades:.2f}\n")
print("-"*40)
print("PARCELAMENTO")
print("-"*40)
print(f"Acréscimo de parcelamento: {taxa_parcelamento:.2f}(%)")
print(f"Valor total parcelado: R$ {valorcompratx:.2f}")
print(f"Valor da parcela: R$ {valordaparcela:2f}\n")
print("-"*40)

