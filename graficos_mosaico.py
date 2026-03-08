import matplotlib.pyplot as plt
from cycler import cycler
import numpy as np

mosaico = 'AA;BB;CD'
fig = plt.figure(figsize = (10,12))
espacamento = {'wspace': 0.5, 'hspace': 0.5}
axs = fig.subplot_mosaic(mosaico, gridspec_kw=espacamento)

cores = ['#73979DFF','#DADCD7FF','#0F1342FF','#EFB540FF', '#41485FFF', '#747669FF']
ciclo_cores = cycler('color', cores)
plt.rc('axes', prop_cycle=ciclo_cores)

# GRÁFICO 1 -----------------------------------------------
meses = ['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun', 'Jul', 'Ago', 'Set', 'Out', 'Nov', 'Dez']
vendas = [85, 90, 78, 92, 88, 96, 94, 98, 100, 102, 105, 108]


axs['A'].plot(meses, vendas, color=cores[-2])

# adicionando um vspan para destacar o intervalo de meses com vendas a partir de julho
axs['A'].axvspan(6, 11, color=cores[3], alpha=0.15)

# adicionando texto para destacar o intervalo de meses com vendas a partir de julho
axs['A'].text(6.2, 80, 'Recuperação de crescimento', fontsize=12, color=cores[2])

# usando o np where, crie uma lista de marcadores x para o valor mínimo e o para o resto
marcadores = np.where(vendas == np.min(vendas), 'x', 'o')
for posicao, marcador in enumerate(marcadores):
    if marcador == 'x':
        cor = '#7A172BFF'
        tamanho = 80
    else:
        cor = cores[-2]
        tamanho = 30
    axs['A'].scatter(meses[posicao], vendas[posicao], marker=marcador, s=tamanho, color=cor)
    axs['A'].annotate(vendas[posicao], color=cor, xy=(meses[posicao], vendas[posicao]), xytext=(-5, 5), textcoords='offset points')

axs['A'].set_ylabel('Vendas (em milhares)')
axs['A'].set_title('Crescimento das Vendas ao Longo do Ano')

axs['A'].set_yticks([])
axs['A'].tick_params(axis='x', length=0)
axs['A'].set_frame_on(False)

# GRÁFICO 2 -----------------------------------------------
produtos = ['Produto A', 'Produto B', 'Produto C', 'Produto D', 'Produto E']
quantidades = [23, 45, 17, 30, 37]
dados_ordenados = sorted(zip(quantidades, produtos))  # por quantidade
quantidades_ordenadas = [x[0] for x in dados_ordenados]
produtos_ordenados = [x[1] for x in dados_ordenados]

barras = axs['B'].barh(produtos_ordenados, quantidades_ordenadas, color = cores[2])

axs['B'].bar_label(barras, labels=[max(quantidades_ordenadas) if x == max(quantidades_ordenadas) else '' for x in quantidades_ordenadas],
              padding=3, fontsize=10, fontweight='bold')

# retirando as bordas do gráfico
axs['B'].set_frame_on(False)

# retirando o eixo x
axs['B'].set_xticks([])
axs['B'].tick_params(axis='y', length=0)

# destacando a barra do produto com maior quantidade vendida
for i, barra in enumerate(barras):
    if i != quantidades_ordenadas.index(max(quantidades_ordenadas)):
        barras[i].set_color(cores[1])
        


axs['B'].set_title('Quantidade de Produtos Vendidos')

# GRÁFICO 3 -----------------------------------------------
categorias = ['Eletrônicos', 'Roupas', 'Alimentos', 'Livros']
quantidades = [45, 30, 15, 10]
destaque = [0.1, 0, 0, 0]  # destacar a primeira fatia

axs['C'].pie(quantidades, colors= cores, autopct='%.1f', pctdistance=1.15, explode=destaque)
axs['C'].set_title('Distribuição de Categorias de Produtos em Porcentagem')
axs['C'].legend(labels=categorias, bbox_to_anchor=(0, 0))

# GRÁFICO 4 -----------------------------------------------
anos = [2018, 2019, 2020, 2021]
vendas_online = [5, 10, 15, 20]
vendas_loja = [10, 8, 6, 4]

barra_online = axs['D'].bar(anos, vendas_online, label='Online', color = cores[0])
barra_loja = axs['D'].bar(anos, vendas_loja, bottom=vendas_online, label='Loja', color = cores[1])
axs['D'].bar_label(barra_online, labels=vendas_online, fontsize=10, fontweight='bold', label_type='center')
axs['D'].bar_label(barra_loja, labels=vendas_loja, fontsize=10, fontweight='bold', label_type='center')

# forçar os anos a serem exibidos como inteiros
axs['D'].set_xticks(ticks=anos)
axs['D'].set_yticks([])
axs['D'].tick_params(axis='x', length=0)
axs['D'].set_frame_on(False)

axs['D'].set_ylabel('Vendas (em milhões)')
axs['D'].set_title('Vendas Online vs Loja')
axs['D'].legend()

# título da figura
fig.suptitle('Análise de Vendas', fontsize=20, color=cores[-1])

# salvando a figura
plt.savefig('Graficos_Analise_de_vendas.png', dpi=300)

# mandando fazer a figura toda
plt.show()
