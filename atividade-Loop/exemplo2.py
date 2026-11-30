# exemplo: Para senhas, a pessoa somente ter 3 tentativas de login

numero = int(input("Digite o número: "))

for multiplicador in range(11):
    resultado= numero * multiplicador
    print(numero, "x", multiplicador, "=", resultado)