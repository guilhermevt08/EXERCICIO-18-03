import os   
os.system('cls')
# Inicialização dos acumuladores e contadores
soma_geral = 0
qtd_geral = 0

soma_pares = 0
qtd_pares = 0

qtd_impares = 0

print("--- Analisador de Números (Digite 0 para encerrar) ---")

while True:
    try:
        num = int(input("Digite um número inteiro positivo: "))

        if num == 0:
            break  # Encerra a leitura
        
        if num < 0:
            print("Por favor, digite apenas números POSITIVOS.")
            continue

        # Estatísticas Gerais
        soma_geral += num
        qtd_geral += 1

        # Verificação de Par ou Ímpar
        if num % 2 == 0:
            soma_pares += num
            qtd_pares += 1
        else:
            qtd_impares += 1

    except ValueError:
        print(" Entrada inválida! Digite apenas números inteiros.")

# Cálculos e Exibição dos Resultados
print("\n" + "="*40)
print("             RESULTADOS")
print("="*40)

if qtd_geral > 0:
    media_geral = soma_geral / qtd_geral
    
    print(f"Total de números pares:   {qtd_pares}")
    print(f"Total de números ímpares: {qtd_impares}")
    
    # Média dos pares (evitar divisão por zero se não houver pares)
    if qtd_pares > 0:
        media_pares = soma_pares / qtd_pares
        print(f"Média dos valores pares:  {media_pares:.2f}")
    else:
        print("Média dos valores pares:  Nenhum par digitado")

    print(f"Média geral dos números:  {media_geral:.2f}")
else:
    print("Nenhum número foi inserido.")

print("="*40)