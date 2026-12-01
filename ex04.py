################################################################
# Descrição: Escrever um programa que possibilite calcular a   #
# área total em metros de uma residência solicitando o nome, a #
# largura e o comprimento de cômodos. Pergunta ao usuário se   #
# deseja continuar. Caso responda "NÃO", apresenta a área total#
# acumulada da residência.                                     #
# Parâmetros de entrada: Nome do cômodo, largura (m),          #
# comprimento (m) e a resposta para continuar (SIM/NÃO).       #
# Valores de saída: A área individual de cada cômodo e o valor #
# total acumulado da área residencial.                         #
# Autor: Miguel Duccini Cunha de Freitas                                  #
################################################################

area_total = 0

while True:
    nome = input("Digite o nome do cômodo: ")
    largura = int(input(f"Digite a largura do cômodo (m): "))
    comprimento = int(input(f"Digite o comprimento do cômodo (m): "))

    area_comodo = largura * comprimento
    area_total += area_comodo

    print(f"Área do cômodo {nome}: {area_comodo:.2f} m²")

    continuar = input("Deseja continuar calculando novos cômodos? (Digite NÃO para parar): ").strip().upper()
    if continuar == "NÃO" or continuar == "NAO":
        break

print(f"\nÁrea total acumulada da residência: {area_total:.2f} m²")