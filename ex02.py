################################################################
# Descrição: Escrever um programa que calcule e apresente o      #
# somatório do número de grãos de trigo que se pode obter num  #
# tabuleiro de xadrez, obedecendo à seguinte regra: colocar um #
# grão de trigo no primeiro quadro e nos quadros seguintes o   #
# dobro do quadro anterior (até o sexagésimo quarto quadro).   #
# Parâmetros de entrada: Nenhum (o tabuleiro possui 64 quadros #
# fixos definidos por regra matemática).                       #
# Valores de saída: O somatório total de grãos de trigo no       #
# tabuleiro de xadrez.                                         #
# Autor: Miguel Duccini Cunha de Freitas                                    #
################################################################

soma = 0
graos = 1

for i in range(1, 65):
    soma += graos
    graos *= 2

print(f"O somatório total de grãos de trigo no tabuleiro é: {soma}")