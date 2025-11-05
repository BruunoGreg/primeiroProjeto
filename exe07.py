# idade < 12 = Criança
# idade < 18 = Adolescente
# idade > 60 = Adulto
# idade < 60 = Idoso

# Entrada
idade = int(input("Digite sua idade: "))

if idade < 12:
    classificacao = "Criança"
elif idade < 18:
    classificacao = "Adolescente"
elif idade < 60:
    classificacao = "Adulto"
else:
    classificacao = "Idoso"

# Saída
print(f"A pessoa é: {classificacao}")

