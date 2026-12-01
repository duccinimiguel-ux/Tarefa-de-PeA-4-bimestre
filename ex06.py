################################################################
# Descrição: Elaborar um programa que leia 20 elementos reais  #
# para temperaturas em graus Celsius, armazenando em uma       #
# matriz/vetor. Apresenta a menor, a maior e a média das       #
# temperaturas lidas.                                          #
# Parâmetros de entrada: 20 valores reais correspondentes às   #
# temperaturas em graus Celsius.                               #
# Valores de saída: A menor temperatura, a maior temperatura e #
# a média das temperaturas lidas.                              #
# Autor: Miguel Duccini Cunha de Freitas                                    #
################################################################

temperaturas = []

for i in range(20):
    temp = float(input(f"Digite a temperatura {i+1} (°C): "))
    temperaturas.append(temp)

menor = min(temperaturas)
maior = max(temperaturas)
media = sum(temperaturas) / len(temperaturas)

print(f"\nMenor temperatura: {menor:.2f} °C")
print(f"Maior temperatura: {maior:.2f} °C")
print(f"Média das temperaturas: {media:.2f} °C")