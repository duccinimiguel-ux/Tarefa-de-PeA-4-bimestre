################################################################
# Descrição: Ler uma matriz A de 20 elementos inteiros.        #
# Construir uma matriz B onde cada elemento é o somatório de 1 #
# até o valor do elemento correspondente em A. Apresentar os   #
# elementos da matriz B.                                       #
# Parâmetros de entrada: 20 elementos inteiros para a matriz A.#
# Valores de saída: Os elementos da matriz B com os            #
# somatórios calculados.                                       #
# Autor: Miguel Duccini Cunha de Freitas                                    #
################################################################

matriz_a = []
for i in range(20):
    val = int(input(f"Digite o elemento {i+1} da matriz A: "))
    matriz_a.append(val)

matriz_b = []
for val in matriz_a:
    soma = sum(range(1, val + 1))
    matriz_b.append(soma)

print("\nElementos da matriz B:")
for i, val in enumerate(matriz_b):
    print(f"B[{i+1}] = {val}")