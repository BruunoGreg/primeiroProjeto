
# SÍMBOLO DE OPERAÇÃO 
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))
operacao = input("Digite o símbolo da operação (+, -, *, /): ")


if operacao == '+':
    resultado = num1 + num2
elif operacao == '-':
    resultado = num1 - num2
elif operacao == '*':
    resultado = num1 * num2
elif operacao == '/':
    resultado = num1 / num2
    
# Resposta
print(f"Resultado: {resultado}")