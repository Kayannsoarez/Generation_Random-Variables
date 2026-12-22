import math
import matplotlib.pyplot as plt

# inicialização das listas de valores, números aleatórios e da CDF
valor = []
num = []
cdf = []

# parâmetros da distribuição normal: média (u) e desvio padrão (g), raiz da variância 3
u = 2
g = math.sqrt(3)
pi = math.pi

# multiplicador (a) e incremento (b) do gerador congruente linear
a = 1664525
b = 1013904223

# inicialização das somas e do número de amostras (n)
soma = 0
total = 0
n = 10000

# inicialização da semente (seed) e do módulo (m) do gerador congruente linear
seed = 10
m = 2**32

# Gerador de números aleatórios a partir de uma distribuição normal padrão
def Gaussian(seed):
    while True:
        # gerando dois novos números aleatórios utilizando a fórmula do congruente linear
        seed = (a * seed + b) % m
        x = seed / m
        seed = (a * seed + b) % m
        y = seed / m
        # aplicando a transformação de Box-Muller para obter amostras da distribuição normal padrão
        w = math.sqrt(-2.0 * math.log(x)) * math.cos(2 * pi * y)
        z = math.sqrt(-2.0 * math.log(x)) * math.sin(2 * pi * y)
        yield w

# Instanciação do gerador de números aleatórios a partir da distribuição normal padrão
gaussian_gen = Gaussian(seed)  

# laço para gerar 10000 variáveis aleatórias
for i in range(n):
    # Geração da amostra a partir da distribuição normal com média u e desvio padrão g
    k = next(gaussian_gen) * g + u

    # Adiciona a amostra na lista de valores
    valor.append(k)
    # ordenação da lista para plotagem da CDF
    valor.sort(reverse=False)

# Calcula a soma das amostras geradas
soma = sum(valor)
# Calcula a média das amostras
media = soma / n  
print("Média:", media)

# Laço para calcular a variância
for i in range(n):
    total += (valor[i] - media) ** 2

# Calcula a variância das amostras
variancia = total / n
print("Variância:", variancia)

# plotando o histograma das variáveis aleatórias geradas
plt.hist(valor, 20)
plt.title("Histograma")
plt.show()

# Laço para calcular a CDF
for v in valor:
    # Cálculo da proporção de amostras menores ou iguais a cada valor e adição na lista
    cdf.append(sum([1 for i in valor if i <= v])/n)

# plotando a função de distribuição acumulada (CDF)
plt.plot(valor, cdf)
plt.title("CDF")
plt.show()
