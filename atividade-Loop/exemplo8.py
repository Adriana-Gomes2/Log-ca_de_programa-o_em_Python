#Sistema de controle de estoque

estoque = int(input("Estoque inicial: "))

while estoque > 0 :
    print("Item retirado. Restavam:", estoque)
    estoque = estoque - 1 

print("Estoque esgotado")