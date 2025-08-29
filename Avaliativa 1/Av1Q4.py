
nota1 = float(input("Digite a nota 1 do aluno: \n"))  
nota2 = float(input("Digite a nota 2 do aluno: \n"))  
media = 7                                                           # a media declarada foi 7  e então ele pega soma as duas notas e então divide por 2 
if (nota1 + nota2) / 2 >= 7:
    print("Situação: Aprovado")                                 

else:
    print("Situação: Reprovado")

if (nota1 + nota2) / 2 == 10:
    print("Situação Aprovado com Distinção")