#Informar o projeto entre 1 e 4, sabendo que os projetos 2 e 3, são os mesmos tipos

projeto = int (input("numero projeto: "))
match projeto : 
    case 1 : reajuste = 0.15
    case 2 | 3 : 
        reajuste = 0.10
    case 4 : reajuste = 0.05
    case _ : reajuste = 0.0

print ("reajuste", reajuste * 100, "%")