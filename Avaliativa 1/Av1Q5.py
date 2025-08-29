numero1 = int(input("Digite o número 1: \n"))
numero2 = int(input("Digite o número 2: \n"))
numero3 = int(input("Digite o número 3: \n"))

if numero1 > numero2 and numero1 > numero3:                               #ele comparar o numero1 com o numero2 e ainda compara com o numero3
    print(f"o número {numero1} é maior que o  {numero2} e o {numero3}")

if numero2 > numero1 and numero2 > numero3:                             #ele compara o numero2 com o numero 1 e ainda compara com o numero3
    print(f"O número {numero2} é maior que o  {numero1} e o {numero3}")

if numero3 > numero1 and numero3 > numero2:                             #ele compara o numero3 com o numer1 e ainda compara com o numero2
    print(f"o número {numero3} é maior que {numero1} e o {numero2}")