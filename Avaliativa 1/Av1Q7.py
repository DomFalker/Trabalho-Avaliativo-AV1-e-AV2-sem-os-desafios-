contador = 0

resposta1 ="sim"                                                                                    #contadors simpples e duas strings
resposta2 ="nao"

pergunta1 = input("Telefonou para a vítima ?  \n")
pergunta2 = input("Esteve no local do crime ?   \n")
pergunta3 = input("Mora perto da vítima ?   \n")
pergunta4 = input("Devia para a vítima ?  \n")
pergunta5 = input("Já trabalhou com a vítima ?  \n")
###############################################################
if pergunta1 == resposta1:
    contador+=1
if pergunta2 == resposta1:                                                      #a cada pergunta respondida com sim ele soma +1     
    contador+=1                                                                 # logo se todas as respostas forem não ele irar printar inocente
if pergunta3 == resposta1:
    contador+=1
if pergunta4 == resposta1:
    contador+=1
if pergunta5 == resposta1:
    contador+=1
################################################################
if contador >= 5:
    print("Assasino")
elif contador == 4:
    print("Cúmplice")
elif contador == 3:
    print("suspeito")                                                               # aqui é aonde acontece o print das acusações
elif contador <= 2:
    print("Inocente") 
