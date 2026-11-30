#Sistema de vendas

total = 0
vendas = 0

for dia in range (1,7):
    venda = float (input("Informe o valor das vendas: "))
    if venda > 800:
        vendas = vendas + 1
    total = venda + total 
media = total / 6 

print("total:", total)
print("media:", media)
print("Vendas que ultrapassaram em R$800 é de", vendas, "dia(s)")