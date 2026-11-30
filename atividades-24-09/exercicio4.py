#Sistema de verificação de presença

periodo = int(input("Digite o periodo (1-manhâ, 2-tarde, 3-noite): "))
alunos = int(input("Digite a quantidade de alunos presentes: "))

match periodo:
    case 1 if alunos > 20:
        print("Turma da manhã com alta presença.")
    case 2 if alunos > 20:
        print("Turma da tarde com alta presença.")
    case 3 if alunos > 20:
            print("Turma da noite com alta presença.")
    case _:
          print("Baixa presença.")
                
# if para considerar se verdadeiro ou falso