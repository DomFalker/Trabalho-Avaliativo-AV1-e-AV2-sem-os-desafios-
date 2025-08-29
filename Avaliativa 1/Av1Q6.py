horario = input("Digite o horário que você estuda: \n").lower()
matutino = "m"
vespertino = "v"
noturno = "n"
                                                #poderia estar mais organizado porém como é um trabalho único e não precisarei fazer manutenção depois ou coisa do tipo  deixei assim mesmo
if horario == "m":
    print("Bom dia!")
elif horario == "v":
    print("Boa tarde!")
elif horario == "n":
    print("Boa noite!")
else:
    print("ERrOr")