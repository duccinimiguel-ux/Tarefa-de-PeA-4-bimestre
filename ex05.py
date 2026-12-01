################################################################
# Descrição: Elaborar um programa que apresente resultado      #
# inteiro da divisão de dois números (dividendo e divisor)     #
# usando laço de repetição, sem utilizar o operador aritmético #
# de divisão com quociente inteiro.                            #
# Parâmetros de entrada: O dividendo e o divisor (inteiros).   #
# Valores de saída: O quociente inteiro (quantas vezes o       #
# divisor cabe no dividendo) e o resto.                        #
# Autor: Miguel Duccini Cunha de Freitas                                   #
################################################################

dividendo = int(input("Digite o valor do dividendo: "))
divisor = int(input("Digite o valor do divisor: "))

if divisor == 0:
    print("Erro: Divisão por zero não é permitida.")
else:
    quociente = 0
    resto = dividendo

    while resto >= divisor:
        resto -= divisor
        quociente += 1

    print(f"O quociente inteiro da divisão é: {quociente}")
    print(f"O resto da divisão é: {resto}")