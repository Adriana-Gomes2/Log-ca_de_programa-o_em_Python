#While True = Repita até que

while True:
    valor = int(input("Digite um número positivo: "))
    if valor > 0:
        break

print("Número aceito:", valor)