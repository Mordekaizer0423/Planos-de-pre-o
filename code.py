print("informe a quantidade de GB usados no mes para que possamos calcular o valor que deve ser pago")

GB = int(input("digite aqui a quantidade utilizada:"))

if GB <= 100:
    print("o valor a ser pago é R$20")

elif GB <= 500:
    valor = 20+(GB-100)*0.10
    print(f"o valo que deve ser pago é R${valor}")

elif GB > 500:
    valor = 20+(400*0.10)+(GB-500)*0.25
    print(f"o valor a ser pago é R${valor}")

else:

    print("Não foi possível calcular quanto deve ser pago, favor colocar um numero compatível")
