#Sistema de estoque

estoque_inicial = int(input("Informe o estoque inicial: "))
qtd_reposicao = 0

while estoque_inicial < 150:
    reposicao = int(input("Informe a quantidade de cadernos recebida: "))
    if reposicao > 0:
        estoque_inicial = estoque_inicial + reposicao
        qtd_reposicao = qtd_reposicao + 1

print("Estoque final:", estoque_inicial)
print("Reposições efetuadas:", qtd_reposicao)
 