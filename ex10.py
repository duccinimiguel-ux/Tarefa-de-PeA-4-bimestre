################################################################
# Descrição: Ler uma matriz A com dez elementos numéricos      #
# inteiros. Apresentar o total de elementos ímpares e o        #
# percentual deles em relação ao total de elementos.           #
# Parâmetros de entrada: 10 elementos numéricos inteiros para  #
# a matriz A.                                                  #
# Valores de saída: O total de elementos ímpares e o           #
# percentual correspondente (%).                               #
# Autor: [Seu Nome Completo]                                   #
################################################################

matriz_a = []
for i in range(10):
    val = int(input(f"Digite o {i+1}º elemento inteiro: "))
    matriz_a.append(val)

impares = 0
for val in matriz_a:
    if val % 2 != 0:
        impares += 1

percentual = (impares / len(matriz_a)) * 100

print(f"\nTotal de elementos ímpares: {impares}")
print(f"Percentual de elementos ímpares: {percentual:.2f}%")