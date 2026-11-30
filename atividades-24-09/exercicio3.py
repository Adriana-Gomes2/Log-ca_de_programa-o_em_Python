#Verificação de dia útil com match e case

dia = int(input("Dia semana de 1 a 7: "))

match dia : 
    case 1 | 2 | 3 | 4 | 5 : 
        print ("Dia útil")
    case 6 | 7 : 
        print ("Fim de semana")
    case _ : print ("Por favor!")