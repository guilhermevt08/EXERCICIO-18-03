import os
os.system('cls')
def obter_nota(mensagem):
    while True:
        try:
            nota = float(input(mensagem))
            if 0 <= nota <= 10:
                return nota
            else:
                print(" Nota inválida! Digite um valor entre 0 e 10.")
        except ValueError:
            print(" Entrada inválida! Use apenas números (ex: 7.5).")

print("--- Sistema de Avaliação Escolar ---")

# Solicita as três notas com validação
n1 = obter_nota("Digite a 1ª nota: ")
n2 = obter_nota("Digite a 2ª nota: ")
n3 = obter_nota("Digite a 3ª nota: ")

# Calcula a média aritmética
media = (n1 + n2 + n3) / 3

print("-" * 35)
print(f"Média Final: {media:.1f}")

# Verifica a situação do aluno
if media >= 7:
    print("Situação:  APROVADO")
elif 5 <= media < 7:
    print("Situação:  RECUPERAÇÃO")
else:
    print("Situação:  REPROVADO")