################################################################
# Descrição: Ler 15 elementos reais para uma matriz A.         #
# Construir uma matriz B aplicando a lei: índice par divide    #
# por 2; índice ímpar multiplica por 1.5. Apresentar a matriz B.#
# Parâmetros de entrada: 15 elementos reais para a matriz A.   #
# Valores de saída: Os elementos da matriz B resultantes da    #
# transformação por índice.                                       #
# Autor: Miguel Duccini Cunha de Freitas                       #
################################################################

matriz_a = []
for i in range(15):
    val = float(input(f"Digite o elemento {i+1} da matriz A: "))
    matriz_a.append(val)

matriz_b = []
for i in range(len(matriz_a)):
    if i % 2 == 0:  # Índice par (0, 2, 4...)
        matriz_b.append(matriz_a[i] / 2)
    else:
        matriz_b.append(matriz_a[i] * 1.5)

print("\nElementos da matriz B:")
for i, val in enumerate(matriz_b):
    print(f"B[{i}] = {val:.2f}")