import os
os.system('cls')
# Inicialização de variáveis
total_pagar = 0
continuar = 'S'

print("--- BEM-VINDO AO RESTAURANTE ---")

while continuar.upper() == 'S':
    # Exibição do Cardápio
    print("\nCARDÁPIO DO DIA:")
    print("1. Prato Feito (PF) - R$ 25.00")
    print("2. Lasanha Italiana - R$ 35.00")
    print("3. Salada Caesar    - R$ 20.00")
    print("4. Suco Natural     - R$ 10.00")
    
    # Escolha do prato
    escolha = input("\nDigite o número do prato desejado: ")
    
    # Processamento da escolha
    if escolha == '1':
        total_pagar += 25.00
        print("Item adicionado: Prato Feito")
    elif escolha == '2':
        total_pagar += 35.00
        print("Item adicionado: Lasanha")
    elif escolha == '3':
        total_pagar += 20.00
        print("Item adicionado: Salada Caesar")
    elif escolha == '4':
        total_pagar += 10.00
        print("Item adicionado: Suco Natural")
    else:
        print(" Opção inválida! Nenhum item adicionado.")

    # Pergunta se deseja continuar
    continuar = input("\nDeseja escolher outro prato? (S/N): ")

# Resultado Final
print("\n" + "="*30)
print(f"TOTAL DA CONTA: R$ {total_pagar:.2f}")
print("Obrigado e volte sempre! ")
print("="*30)