import math
import matplotlib.pyplot as plt

# inicialização das listas de valores e da CDF
valor = []
cdf = []

# parâmetro da distribuição de Cauchy: escala (alpha)
alpha = 3
pi = math.pi

# multiplicador (a) e incremento (b) do gerador congruente linear
a = 1664525
b = 1013904223

# inicialização da semente (seed) e do módulo (m) do gerador congruente linear
seed = 10
m = 2**32

# laço para gerar 10000 variáveis aleatórias
for i in range(10000):
    # gerando um novo número aleatório utilizando a fórmula do congruente linear
    seed = (a * seed + b) % m
    u = seed / m

    # aplicando a transformação inversa para obter uma amostra da distribuição de Cauchy
    x = alpha * math.tan(pi * (u - 0.5))

    # adição da amostra à lista
    valor.append(x)

    # ordenação da lista para plotagem da CDF
    valor.sort()

# cálculo da média das amostras
E = sum(valor)/10000
print("Media {}".format(E))

# laço para calcular a variância das amostras
total = 0
for i in range(10000):
    total += (valor[i] - E)**2

Var = total/10000
print("Variancia {}".format(Var))

# plotando o histograma das variáveis aleatórias geradas
plt.hist(valor, bins=50, range=(-50, 50))
plt.title("Histograma")
plt.show()

# laço para calcular a CDF
for i in range(10000):
    # cálculo da proporção de amostras menores ou iguais a cada valor e adição na lista
    cdf.append((i + 1) / 10000)

# plotando a função de distribuição acumulada (CDF)
plt.plot(valor, cdf)
plt.title("CDF")
plt.xlim(-50, 50)
plt.ylim(0, 1)
plt.show()
