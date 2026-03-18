import os 

os.system('cls')

while True:
    try:
        # Solicita a nota e converte para número decimal (float)
        nota = float(input("Digite a nota do aluno (entre 0 e 10): "))

        # Verifica se a nota está dentro do intervalo permitido
        if 0 <= nota <= 10:
            break  # Sai do laço se a nota for válida
        else:
            print("Erro: A nota deve ser entre 0 e 10. Tente novamente.")
            
    except ValueError:
        # Caso o usuário digite letras ou símbolos em vez de números
        print("Entrada inválida! Por favor, digite um número.")

# Exibe a nota final validada
print(f"A nota informada foi: {nota}")