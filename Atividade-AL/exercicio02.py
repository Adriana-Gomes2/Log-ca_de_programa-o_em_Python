#Sistema de controle de horas trabalhadas e cálculo de sálario

nome_funcionario = input ("Informe o nome do funcionário: ")
horas_trabalhadas = float(input("Digite a quantidade de horas trabalhadas no mês: "))
valor_hora = float(input("Digite o valor recebido por hora: "))

salario = horas_trabalhadas * valor_hora

print("salário bruto:", salario)
