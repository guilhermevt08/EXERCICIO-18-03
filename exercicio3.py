import os
os.system('cls')
# Definimos as credenciais corretas (o "gabarito")
LOGIN_CORRETO = "paulo"
SENHA_CORRETA = "22"

print("--- Sistema de Login ---")

while True:
    # Solicita os dados ao usuário
    usuario = input("Digite o seu login: ")
    senha = input("Digite a sua senha: ")

    # Verifica se ambos os dados coincidem com o esperado
    if usuario == LOGIN_CORRETO and senha == SENHA_CORRETA:
        print("\nAcesso concedido! Bem-vindo ao sistema.")
        break  # Sai do loop apenas se acertar os dois
    else:
        print("\nLogin ou senha incorretos. Tente novamente.\n")

# O programa só chega aqui após o break
print("Encerrando programa...")