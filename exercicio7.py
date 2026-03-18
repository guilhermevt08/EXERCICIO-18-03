import os
os.system('cls')   
# Inicialização das variáveis
soma_notas = 0
contador = 0
continuar = 'S'

print("--- Calculadora de Média Dinâmica ---")

while continuar.upper() == 'S':
    try:
        # Solicita a nota
        nota = float(input(f"Digite a {contador + 1}ª nota: "))
        
        # Validação simples de nota
        if 0 <= nota <= 10:
            soma_notas += nota  # Acumula a nota
            contador += 1       # Incrementa o contador de iterações
        else:
            print(" Nota inválida! Digite um valor entre 0 e 10.")
            continue # Pula o restante do laço para não perguntar se quer continuar
            
    except ValueError:
        print(" Erro! Digite apenas números.")
        continue

    # Pergunta ao usuário se deseja inserir mais notas
    continuar = input("Deseja inserir mais uma nota? (S/N): ")

# Processamento final
if contador > 0:
    media = soma_notas / contador
    print("\n" + "="*30)
    print(f"Quantidade de notas: {contador}")
    print(f"Média Aritmética: {media:.2f}")
    print("="*30)
else:
    print("\nNenhuma nota válida foi informada.")