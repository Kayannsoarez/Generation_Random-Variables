import math
import matplotlib.pyplot as plt

# inicialização das listas de valores e da CDF
valor = []
cdf = []

# parâmetro da distribuição exponencial: taxa lambda (h)
h = 4

# multiplicador (a) e incremento (b) do gerador congruente linear
a = 3
b = 7

# inicialização da semente (seed) e do módulo (m) do gerador congruente linear
seed = 10
m = 2**32

# laço para gerar 10000 variáveis aleatórias
for i in range(10000):
   # gerando um novo número aleatório utilizando a fórmula do congruente linear
   seed = (a * seed + b) % m
   r = seed / m

   # aplicando a transformação inversa para obter uma amostra da distribuição exponencial
   w = math.log(1-r)/h*(-1)

   # adição da amostra à lista
   valor.append(w)

   # ordenação da lista para plotagem da CDF
   valor.sort(reverse=False)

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
plt.hist(valor,20)
plt.title("Histograma")
plt.show()

# laço para calcular a CDF
for i in range(10000):
   # cálculo da proporção de amostras menores ou iguais a cada valor e adição na lista
   cdf.append((i + 1) / 10000)

# plotando a função de distribuição acumulada (CDF)
plt.plot(valor,cdf)
plt.title("CDF")
plt.show()
