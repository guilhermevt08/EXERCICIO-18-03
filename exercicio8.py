import os
os.system('cls')    
# Inicialização das variáveis
soma = 0
quantidade = 0

print("--- Calculadora de Média (Digite um número negativo para parar) ---")

while True:
    try:
        # Solicita o valor inteiro
        valor = int(input("Digite um valor inteiro positivo: "))

        # Condição de parada: se o valor for negativo, sai do laço
        if valor < 0:
            break

        # Acumula o valor e conta a entrada
        soma += valor
        quantidade += 1
        
    except ValueError:
        print(" Entrada inválida! Por favor, digite apenas números inteiros.")

# Processamento e exibição do resultado final
if quantidade > 0:
    media = soma / quantidade
    print("\n" + "="*35)
    print(f"Quantidade de números digitados: {quantidade}")
    print(f"Soma total: {soma}")
    print(f"Média Aritmética: {media:.2f}")
    print("="*35)
else:
    print("\nNenhum número positivo foi inserido.")