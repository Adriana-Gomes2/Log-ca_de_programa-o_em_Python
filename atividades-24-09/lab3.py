#Cálculo da média de notas 

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))

media = ((nota1 + nota2 + nota3)/3)

if media >= 6:
    situação = "aprovado"
elif media >= 4:
    situação = "recuperação"
else:
    situação = "Reprovado"

print ("média:", media)
print ("Situação:", situação)