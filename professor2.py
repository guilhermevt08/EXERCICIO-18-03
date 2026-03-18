import os

# Limpar terminal
os.system("cls")

login_correto = "Paulo"
senha_correta = "123" 

while True:
    login = input("Digite o login: ")
    senha = input("Digite a senha: ")
    
    login_esta_corrreto = login == login_correto
    senha_esta_correta = senha == senha_correta
    
    if login_esta_corrreto and senha_esta_correta:
        print("Bem-vindo ao Sistema!")
        break
    
    else:
        print("Login ou senha inválidos...")
        print("Tente novamente...\n")
        