import os   
os.system('cls')    
import os

# Inicialização das variáveis
total_familias = 0
soma_salarios = 0
soma_filhos = 0
maior_salario = None
menor_salario = None

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

while True:
    print("\n" + "="*30)
    print("   PESQUISA DE HABITANTES")
    print("="*30)
    print("1 | Adicionar família")
    print("2 | Sair e exibir resultados")
    print("-" * 30)
    
    opcao = input("Escolha uma opção: ")

    if opcao == '1':
        limpar_tela()
        try:
            print("--- Cadastro de Família ---")
            salario = float(input("Salário da família: R$ "))
            filhos = int(input("Número de filhos: "))

            # Atualiza estatísticas
            total_familias += 1
            soma_salarios += salario
            soma_filhos += filhos

            # Lógica para maior e menor salário
            if maior_salario is None or salario > maior_salario:
                maior_salario = salario
            
            if menor_salario is None or salario < menor_salario:
                menor_salario = salario

            print("\n✅ Dados registrados!")
            input("Pressione Enter para continuar...")
            limpar_tela()

        except ValueError:
            print("\n❌ Erro: Digite valores numéricos válidos.")
            input("Pressione Enter para tentar novamente...")
            limpar_tela()

    elif opcao == '2':
        limpar_tela()
        print("="*40)
        print("      RESULTADO FINAL DA PESQUISA")
        print("="*40)
        
        if total_familias > 0:
            media_salarial = soma_salarios / total_familias
            media_filhos = soma_filhos / total_familias
            
            print(f"a) Total de famílias pesquisadas: {total_familias}")
            print(f"b) Média salarial da população: R$ {media_salarial:.2f}")
            print(f"c) Média do número de filhos: {media_filhos:.1f}")
            print(f"d) Maior salário registrado: R$ {maior_salario:.2f}")
            print(f"e) Menor salário registrado: R$ {menor_salario:.2f}")
        else:
            print("Nenhum dado foi inserido no sistema.")
            
        print("="*40)
        print("Encerrando programa...")
        break # Sai do loop e finaliza
    
    else:
        print("\n⚠️ Opção inválida! Tente novamente.")