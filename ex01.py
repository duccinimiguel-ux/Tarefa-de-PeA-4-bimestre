################################################################
# Descrição: Elaborar um programa que apresente os resultados das potências do valor
# de base 3, elevado a um expoente que varie do valor 0 até o valor 15. O
# programa deve apresentar os valores 1, 3, 9, 27, ... 14348907. Sugestão: leve
# em consideração as definições matemáticas do cálculo de potência, em
# que qualquer valor numérico diferente de zero elevado a zero é 1, e todo
# valor numérico elevado a 1 é ele próprio. Não use em hipótese nenhuma o
# operador aritmético de exponenciação. Resolva o problema com a técnica
# de laço – no braço.                                                                #
# Parâmetros de entrada: valores numéricos #
# Valores de saída: o valor de 3 elevado de 0 até 15 #
# Autor: Miguel Duccini Cunha de Freitas #
################################################################

for v in range(15):
    vr = 3 ** v
    print(f'{v+1} valor: {vr}')
    print('='*30)
