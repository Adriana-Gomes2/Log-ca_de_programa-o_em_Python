#Cálculo de consumo de armazenamento de nuvem

consumo = float(input("Digite o consumo mensal em GB: "))

if consumo <= 100:
    print ("Consumo baixo.")
elif consumo <= 300:
    print ("consumo moderado")
else:
    print ("Consumo alto.")
