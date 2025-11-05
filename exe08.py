# idade < 12 = Criança
# idade < 18 = Adolescente
# idade > 60 = Adulto
# idade < 60 = Idoso

idade = int(input("Digite sua idade: "))
match idade:
    case _ if  idade < 12:
        print("Criança")
    case _ if idade < 18:
        print("Adolescente")
    case _ if idade < 60:
        print("Adulto")
    case _ if idade >= 60:
        print("Idoso")
    case _:
        print("Idade Inválida")

