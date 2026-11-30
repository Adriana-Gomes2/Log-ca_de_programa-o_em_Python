#Cálculo de consumo de combustível e total do custo de viagem

distancia = float(input("Digite a distância da viagem em km: "))
consumo = float(input("Digite o consumo médio do veículo em km/L: "))
preco_litro = float(input("Digite o preço do litro de combustível: "))

litros = distancia / consumo
custo = litros * preco_litro

print ("Quantidade de litros necessários é de", litros)
print ("O custo total da viagem é de", custo)