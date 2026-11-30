#Sistema de controle de presença

presente = 0
ausente = 0

for i in range(1,13):
    print("Funcionário", i)
    funcionario = int(input("Digite 1 - Presente | 0 - Ausente: "))
    while funcionario > 1:
        print("Opção Inválida")
        funcionario = int(input("Digite 1 - Presente | 0 - Ausente: "))
            
    if funcionario == 1:
        presente = presente + 1
    else :
        ausente = ausente + 1        

percentual = (presente / 12) * 100

print("Quantidade de presentes:", presente)
print("Quantidade de ausentes:", ausente)
print("Percentual de presença é de", percentual, "%")