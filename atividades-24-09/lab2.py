#Sistema de controle de acesso por idade

idade = int (input("Digite a idade do aluno: "))

if idade >= 18:
    print ("Permitido.")
elif idade >= 15 :
    print ("Em breve será permitido")
else: 
    print("Aluno menor de idade. Não permitido!")
