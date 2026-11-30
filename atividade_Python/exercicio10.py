#Controle de entrada e saída de veículos

veiculos = 0

while True:
    menu = int(input("Selecione a opção: 1 - Registrar entrada de veículo | 2 - Registrar saída de veículo | 3 - Consultar quantidade de veículos no pátio | 0 - Encerrar: "))
    match menu: 
        case 1:
            print("Entrada registrada")
            veiculos = veiculos + 1 
        case 2:
            print("Saída registrada")
            if veiculos > 0:
                veiculos = veiculos - 1
        case 3:
            print("Quantidade de veículos no pátio:", veiculos)
        case 0:
            print("Encerrar.")
            break
        case _:
            print("Opção Inválida!")
print("Quantidade de veículos final:", veiculos)