import os
os.system('cls')
# Configurações do sistema
LOGIN_CORRETO = "paulo"
SENHA_CORRETA = "22"
LIMITE_TENTATIVAS = 3

# Inicializa o contador
tentativas = 0

print(f"--- Sistema de Login (Máximo {LIMITE_TENTATIVAS} tentativas) ---")

while tentativas < LIMITE_TENTATIVAS:
    # Solicita os dados
    usuario = input(f"\nTentativa {tentativas + 1}/{LIMITE_TENTATIVAS}\nLogin: ")
    senha = input("Senha: ")

    # Verifica as credenciais
    if usuario == LOGIN_CORRETO and senha == SENHA_CORRETA:
        print("\n Acesso concedido! Bem-vindo.")
        break # Sai do loop com sucesso
    else:
        tentativas += 1 # Soma 1 ao contador de erros
        
        if tentativas < LIMITE_TENTATIVAS:
            print(f" Incorreto! Você ainda tem {LIMITE_TENTATIVAS - tentativas} tentativa(s).")
        else:
            print("\n Acesso bloqueado! Número de tentativas excedido.")

print("\nPrograma finalizado.")