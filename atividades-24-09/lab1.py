'''''
Descritivo

        #entrada
Var temp 
  saida "dig"
ler temperatura


        #processamento
se temp > 28


        #saída
saida "temperatura alta"

se então 
    saida "temperatura normal"

saída "Fim"

'''

#Codigo python

temp = float(input("Digite a temperatura: "))

if temp > 28:
    print ("Atenção: Temperatura elevada.")
else:
    print ("temperatura normal.")

    print ("Fim")
