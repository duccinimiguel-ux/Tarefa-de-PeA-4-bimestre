################################################################
# Descrição: Elaborar um programa que leia sucessivamente      #
# valores numéricos e apresente no final o somatório, a média  #
# e o total de valores lidos. O programa deve parar quando o   #
# usuário fornece um valor negativo (menor que zero).          #
# Parâmetros de entrada: Valores numéricos fornecidos pelo     #
# usuário via teclado.                                         #
# Valores de saída: O somatório, a média e o total de valores  #
# lidos.                                                       #
# Autor: Miguel Duccini Cunha de Freitas                                    #
################################################################

soma = 0
contador = 0

while True:
    valor = float(input("Digite um valor numérico (negativo para parar): "))
    if valor < 0:
        break
    soma += valor
    contador += 1

if contador > 0:
    media = soma / contador
    print(f"\nSomatório: {soma}")
    print(f"Média: {media:.2f}")
    print(f"Total de valores lidos: {contador}")
else:
    print("Nenhum valor positivo foi informado.")