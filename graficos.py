import csv
import matplotlib.pyplot as plt

resultados = {}

with open('resultados/resultados.csv', newline='', encoding='utf-8') as arquivo:
    leitor = csv.DictReader(arquivo)
    for linha in leitor:
        politica = linha['politica']
        if politica not in resultados:
            resultados[politica] = {'capacidades': [], 'hit_ratios': []}
        resultados[politica]['capacidades'].append(int(linha['capacidade']))
        resultados[politica]['hit_ratios'].append(float(linha['hit_ratio']))

for politica, dados in resultados.items():
    plt.figure()
    plt.plot(dados['capacidades'], dados['hit_ratios'], marker='o')
    plt.title('Hit Ratio - ' + politica.upper())
    plt.xlabel('Capacidade do cache')
    plt.ylabel('Hit Ratio (%)')
    plt.grid(True)
    plt.savefig('resultados/grafico_' + politica + '.png')
    plt.close()

print('Graficos gerados na pasta resultados.')
