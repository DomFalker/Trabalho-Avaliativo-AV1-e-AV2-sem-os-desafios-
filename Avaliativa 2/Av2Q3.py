#3 Questão
import math
vezes = 0


while vezes <= 10000000:
    numero1 = int(input("Digite o numero 1: "))
    numero2 = int(input("Digite o numero 2: "))
    vezes += 1
    resposta = numero1 + numero2    
    print(f"a soma é {resposta}")
