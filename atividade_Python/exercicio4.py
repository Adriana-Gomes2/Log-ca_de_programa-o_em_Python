capital_inicial = float(input("Informe o capital inicial: "))
taxa_mensal = float(input("Informe a taxa mensal: "))

for i in range(1,13):
    capital_inicial = capital_inicial + capital_inicial * (taxa_mensal / 100)
    print("Saldo no mês", i)
    print("Saldo acumulado", capital_inicial)