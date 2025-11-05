# Entrada de dados
nome = input("Digite o nome do funcionário: ")
salarioBruto = float(input("Digite o salário bruto: R$  "))

# INSS
if salarioBruto >= 3000:
    inss = salarioBruto * 0.11
elif salarioBruto >= 2000:
    inss = salarioBruto * 0.09
else:
    inss = salarioBruto * 0.08

# Vale Transporte
if salarioBruto >= 2000:
    vale = salarioBruto * 0.06
else:
    vale = salarioBruto * 0.05

# Bônus
if salarioBruto >= 3000:
    bonus = 300
else:
    bonus = 200

# Cargo
if salarioBruto >= 3000:
    cargo = "Acionista"
elif salarioBruto >= 2000:
    cargo = "Gerente"
else:
    cargo = "Vendedor"

# Cálculo do Salário Líquido
salarioliquido = salarioBruto - (inss + vale) + bonus

# saídas
print(f"Nome: {nome}")
print(f"salarioBruto: R$ {salarioBruto:.2f}".replace('.',','))
print(f"Desconto INSS: R$ {inss:.2f}".replace('.',','))
print(f"Desconto Vale Transporte: R$ {vale:.2f}".replace('.',','))
print(f"Bônus: R$ {bonus:.2f}".replace('.',','))
print(f"Cargo: {cargo}")
print(f"Salário Líquido: R$ {salarioliquido:.2f}".replace('.',','))

