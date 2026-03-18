import os
os.system("cls")

soma = 
QUANTIDADES_NOTAS = 3

for i in range(QUANTIDADES_NOTAS):
    while True:
        nota = (input(f"Digite a {i+1}ª nota: "))
        
        if nota >= 0 and nota <= 10:
            soma += nota
            break
        else:
            print("Nota inválida")
            print("Tente novamente...\n")
            
media = soma / QUANTIDADES_NOTAS

if media >= 7:
    resultado = "Aprovado"
elif media >= 5:
    resultado = "Recuperação"
else:
    resultado = "Reprovado"
    
    print(f"Média: {media}")
    print(f"Resultado: {resultado}")