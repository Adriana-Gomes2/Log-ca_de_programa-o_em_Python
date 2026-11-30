#Cálculo de consumo de bateria

bateria_inicial = 100
periodos = 0

while bateria_inicial > 20:
    consumo = int(input("Informe a quantidade de bateria consumida (%): "))
    if consumo > 0:
        bateria_inicial = bateria_inicial - consumo
        periodos = periodos + 1
    if bateria_inicial < 0:
        bateria_inicial = 0

print("Bateria restante:", bateria_inicial, "%")
print("Períodos registrados:", periodos)
print("Necessário recarregar")

