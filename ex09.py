################################################################
# Descrição: Ler matrizes A e B de 12 elementos cada com       #
# validação interna (A aceita apenas divisíveis por 2 ou 3; B  #
# aceita apenas não múltiplos de 5). Criar a matriz C com a    #
# junção de ambas (24 elementos) e apresentar.                 #
# Parâmetros de entrada: Valores numéricos digitados pelo      #
# usuário, validados automaticamente pelo programa.            #
# Valores de saída: Os 24 elementos da matriz C resultante.    #
# Autor: Miguel Duccini Cunha de Freitas                       #
################################################################

matriz_a = []
print("--- Preenchendo a Matriz A (apenas divisíveis por 2 ou 3) ---")
while len(matriz_a) < 12:
    val = int(input(f"Digite o {len(matriz_a)+1}º elemento de A: "))
    if val % 2 == 0 or val % 3 == 0:
        matriz_a.append(val)
    else:
        print("Valor inválido! Deve ser divisível por 2 ou 3. Tente novamente.")

matriz_b = []
print("\n--- Preenchendo a Matriz B (apenas valores não múltiplos de 5) ---")
while len(matriz_b) < 12:
    val = int(input(f"Digite o {len(matriz_b)+1}º elemento de B: "))
    if val % 5 != 0:
        matriz_b.append(val)
    else:
        print("Valor inválido! Não pode ser múltiplo de 5. Tente novamente.")

matriz_c = matriz_a + matriz_b

print("\nElementos da Matriz C (junção de A e B - 24 elementos):")
print(matriz_c)