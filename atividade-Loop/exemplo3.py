#Cálculo de total de valor de vendas

total = 0

for i in range(1,6):
    valor = float(input("Digite o valor da compra: "))
    total = total + valor 

print("Total de vendas: R$", total)