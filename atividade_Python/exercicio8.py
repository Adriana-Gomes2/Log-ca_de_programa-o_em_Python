#Cálculo de pagamento de dividas

divida = 3600
quantidade = 0

while divida > 0:
    pagamento = float(input("Informe o pagamento: R$ "))

    if pagamento > divida:
        pagamento = divida 

    divida = divida - pagamento
    quantidade = quantidade + 1
    print("Saldo restante: R$", divida)
    
print("Quantidade de pagamentos:", quantidade)