import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np

def draw_plot():
    # 1. Ler os dados
    df = pd.read_csv('epa-sea-level.csv')
    x = df['Year']
    y = df['CSIRO Adjusted Sea Level']

    # 2. Criar o scatter plot
    plt.figure(figsize=(12, 6))
    plt.scatter(x, y, label='Dados Originais')

    # 3. Primeira linha de melhor ajuste (todos os dados)
    res = linregress(x, y)
    # Criar um array de anos até 2050 para a projeção
    years_extended = np.arange(df['Year'].min(), 2051)
    plt.plot(years_extended, res.intercept + res.slope * years_extended, 'r', label='Ajuste 1880-2050')

    # 4. Segunda linha de melhor ajuste (apenas de 2000 em diante)
    df_recent = df[df['Year'] >= 2000]
    x_recent = df_recent['Year']
    y_recent = df_recent['CSIRO Adjusted Sea Level']
    res_recent = linregress(x_recent, y_recent)
    
    # Criar array de anos de 2000 a 2050 para a segunda projeção
    years_recent_extended = np.arange(2000, 2051)
    plt.plot(years_recent_extended, res_recent.intercept + res_recent.slope * years_recent_extended, 'g', label='Ajuste 2000-2050')

    # 5. Adicionar rótulos e título
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    plt.legend()
    
    # Salvar e retornar o gráfico (padrão do boilerplate do freeCodeCamp)
    plt.savefig('sea_level_plot.png')
    return plt.gca()