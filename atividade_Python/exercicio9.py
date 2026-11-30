#Controle de idade

while True:
    idade = int(input("Informe a idade: "))
    if idade > 18 and idade < 120:
        print ("Cadastro autorizado!", idade, "anos")
        break
    print("Cadastro não autorizado")
