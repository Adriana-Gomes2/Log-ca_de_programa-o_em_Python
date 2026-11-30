#Sistema de consumo mensal de energia

consumo_total = 0
maior_consumo = 0

for dia in range (1, 8):
    diario = float(input("Informe o consumo diário em kWh: "))
    consumo_total = consumo_total + diario
    if diario > maior_consumo:
        maior_consumo = diario
media = consumo_total / 7

print("Consumo total:", consumo_total, "kWh")
print("Média:", media, "kWh")
print("Maior consumo é de", maior_consumo, "kWh")