#Sistema de validação de notas

while True:
    nota = float(input("Digite uma nota (0 a 10): "))
    if 0 <= nota <= 10:
        break
    print("Nota inválida,", nota)

print("Nota aceita:", nota)