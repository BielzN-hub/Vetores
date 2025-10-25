from collections import deque

vetorExemplo = deque
vetorExemplo = ['Computador', 'Celular', 'Carteira', 'SmartWatch']

status = 0
statusPilha = "S"

while status != 0:
    statusPilha = input("1- REMOVER VALOR DA PILHA 2- INSERIR VALOR NA PILHA 3- LISTAR TOPO DA PILHA, INSIRA QUALQUER OUTRO NUMERO PARA SAIR: ")

    if statusPilha == "S":
        vetorExemplo.pop()
        print(vetorExemplo)
    elif statusPilha == "2":
        vetorExemplo.append(input("Digite o valor a ser inserido na pilha: "))
        print(vetorExemplo)
    elif statusPilha == "3":
        print(vetorExemplo[-1])
    else:
        status = int(input("Digite 1 se desejar sair do programa e 0 se desejar continuar: "))

print("Fim do programa")

print(vetorExemplo) 