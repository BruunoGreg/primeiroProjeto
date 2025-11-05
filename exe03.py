fruta = input("escolha a fruta:")
match fruta:
    case "maça":
        print("é uma maçã")
    case "banana":
        print("é uma banana")
    case _:
        print ("escolha errada - é outra fruta")

  