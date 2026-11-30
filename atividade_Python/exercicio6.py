#Sistema de doações

total = 0
qtd_doacao = 0

while total < 2500:
    doacao = float(input("Informe o valor doado: "))
    if doacao > 0:
        total = total + doacao
        qtd_doacao = qtd_doacao + 1
    
print("Total arrecadado foi de", total)
print("Quantidade de doações é de", qtd_doacao)
print("O valor excedente é de", total - 2500)
