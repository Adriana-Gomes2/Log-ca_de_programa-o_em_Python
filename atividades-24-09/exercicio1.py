#Uso de match e case

#Exemplo: digite o valor entre 1 e 3
''''
valor = int(input("digite valor 1 e 3: "))
match valor :
    case 1 :
        print ("valor", valor)
    case 2 : 
        print ("valor", valor)
    case 3 : 
        print ("valor", valor)
    case _ : 
        print ("por favor!")
'''

    #opção padrão

valor = int(input("digite valor 1 e 3: "))
match valor :
    case 1 | 2 | 3 :
        print ("valor", valor)
    case _ : 
        print ("erro")