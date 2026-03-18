import os
os.system('cls')
import os

# Inicialização das variáveis de controle e estatísticas
soma_salarios = 0
total_pessoas = 0
maior_idade = None
menor_idade = None
mulheres_salario_alto = 0

def limpar_terminal():
    # Limpa o terminal (cls para Windows, clear para Linux/Mac)
    os.system('cls' if os.name == 'nt' else 'clear')

while True:
    print("\n" + "="*30)
    print("      MENU DE PESQUISA")
    print("="*30)
    print("1 | Adicionar pessoa")
    print("2 | Exibir resultados")
    print("3 | Sair")
    print("-" * 30)
    
    opcao = input("Escolha uma opção: ")

    if opcao == '1':
        limpar_terminal()
        try:
            print("--- Cadastro de Dados ---")
            idade = int(input("Idade: "))
            sexo = input("Sexo (M/F): ").strip().upper()
            salario = float(input("Salário: R$ "))

            # a) Acumular dados para média salarial
            soma_salarios += salario
            total_pessoas += 1

            # b) Verificar maior e menor idade
            if maior_idade is None or idade > maior_idade:
                maior_idade = idade
            if menor_idade is None or idade < menor_idade:
                menor_idade = idade

            # c) Quantidade de mulheres com salário >= 5000
            if sexo == 'F' and salario >= 5000:
                mulheres_salario_alto += 1
            
            print("\n Dados adicionados com sucesso!")
            input("\nPressione Enter para voltar ao menu...")
            limpar_terminal()

        except ValueError:
            print("\n Erro: Digite valores numéricos válidos para idade e salário.")
            input("\nPressione Enter para tentar novamente...")
            limpar_terminal()

    elif opcao == '2':
        limpar_terminal()
        print("="*35)
        print("       RESULTADOS DA PESQUISA")
        print("="*35)
        
        if total_pessoas > 0:
            media_salarial = soma_salarios / total_pessoas
            print(f"a) Média salarial do grupo: R$ {media_salarial:.2f}")
            print(f"b) Maior idade: {maior_idade} anos")
            print(f"   Menor idade: {menor_idade} anos")
            print(f"c) Mulheres com salário >= R$ 5.000: {mulheres_salario_alto}")
        else:
            print("Nenhum dado cadastrado ainda.")
            
        print("="*35)
        input("\nPressione Enter para voltar ao menu...")
        limpar_terminal()

    elif opcao == '3':
        print("\nEncerrando programa... Até logo!")
        break
    
    else:
        print("\n Opção inválida! Tente novamente.")
        input("\nPressione Enter...")
        limpar_terminal()