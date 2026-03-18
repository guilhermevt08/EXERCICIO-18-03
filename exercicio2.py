import os

os.system('cls')
def solicitar_nota(ordem):
    while True:
        try:
            nota = float(input(f"Digite a {ordem} nota (0 a 10): "))
            if 0 <= nota <= 10:
                return nota
            else:
                print("Nota inválida! A nota deve estar entre 0 e 10.")
        except ValueError:
            print("Entrada inválida! Digite apenas números.")

# Solicita as duas notas usando a função de validação
nota1 = solicitar_nota("primeira")
nota2 = solicitar_nota("segunda")

# Calcula a média aritmética
media = (nota1 + nota2) / 2

# Exibe os resultados
print("-" * 30)
print(f"Nota 1: {nota1}")
print(f"Nota 2: {nota2}")
print(f"Média Final: {media:.2f}")

# Feedback visual opcional
if media >= 7:
    print("Situação: Aprovado!")
else:
    print("Situação: Reprovado.")