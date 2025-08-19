print("informe a quantidade de GB usados no mes para que possamos calcular o valor que deve ser pago")

GB = float(input("coloque o numero de GB usados aqui:"))

if GB <= 0:
    print("coloque um valor compatível para que possamos calcular")

elif GB <= 100:
    print("você deve pagar R$20")
    
elif GB <= 500:
    valor = 20+(GB-100)*0.10
    print(f"você deve pagar R${valor}")
    
elif GB > 600:
    valor = 20+(400*0.10)+(GB-100)*0.25
    print(f"você deve pagar R${valor}")

