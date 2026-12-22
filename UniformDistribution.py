import matplotlib.pyplot as plt

# inicialização das listas de valores e da CDF
valor = []
cdf = []

# parâmetros da distribuição uniforme: limites do intervalo [a, b]
# também usados como multiplicador (a) e incremento (b) do gerador congruente linear
a = 3
b = 7

# inicialização da semente (seed) e do módulo (m) do gerador congruente linear
m = 2**32
seed = 10

# laço para gerar 10000 variáveis aleatórias
for i in range(10000):
    # gerando um novo número aleatório utilizando a fórmula do congruente linear
    seed = (a*seed+b)%m
    r = seed/m
    
    # transformação do número aleatório do intervalo [0,1) para o intervalo [a,b)
    X = a+(b-a)*r

    # adicionando o valor da variável aleatória na lista "valor"
    valor.append(X)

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
