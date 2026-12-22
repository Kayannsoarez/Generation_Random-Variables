# Generation Random Variables

**Trabalho Computacional: Geração e Observação de Variáveis Aleatórias**

Disciplina: Estatística para Engenharia - TI0111

## Questões

1. Gerar uma sequência de variáveis aleatórias (10000 amostras) com distribuição uniforme no intervalo [3, 7].
   - Mostrar o histograma
   - Mostrar o gráfico da CDF (Cumulative Distribution Function)
   - Calcular a média e variância da Variável Aleatória gerada
   - Arquivo: [UniformDistribution.py](UniformDistribution.py)

2. Gerar uma sequência de variáveis aleatórias com distribuição exponencial (10000 amostras) com parâmetro λ = 4.
   - Mostrar o histograma
   - Mostrar o gráfico da CDF (Cumulative Distribution Function)
   - Calcular a média e variância da Variável Aleatória gerada
   - Arquivo: [ExponentialDistribution.py](ExponentialDistribution.py)

3. Gerar uma sequência de variáveis aleatórias com distribuição de Cauchy (10000 amostras), considerando $\alpha = 3$, com a seguinte pdf:

   $\displaystyle p_X(x) = \frac{\alpha/\pi}{x^2 + \alpha^2}, \quad -\infty < x < \infty, \quad \alpha > 0$

   - Mostrar o histograma
   - Mostrar o gráfico da CDF (Cumulative Distribution Function)
   - Calcular a média e variância da Variável Aleatória gerada
   - Arquivo: [CauchyDistribution.py](CauchyDistribution.py)

4. Gerar uma sequência de variáveis aleatórias com distribuição gaussiana (10000 amostras) com média µ = 2 e variância σ = 3.
   - Mostrar o histograma
   - Mostrar o gráfico da CDF (Cumulative Distribution Function)
   - Calcular a média e variância da Variável Aleatória gerada
   - Arquivo: [GaussianDistribution.py](GaussianDistribution.py)

## Requisitos

```
pip install matplotlib
```

## Como executar

```
python UniformDistribution.py
python ExponentialDistribution.py
python CauchyDistribution.py
python GaussianDistribution.py
```

---

## English

**Computational assignment: Generation and Observation of Random Variables**

Course: Statistics for Engineering - TI0111

1. Generate a sequence of random variables (10,000 samples) with a uniform distribution on the interval [3, 7]: [UniformDistribution.py](UniformDistribution.py)
2. Generate a sequence of random variables with an exponential distribution (10,000 samples) with parameter λ = 4: [ExponentialDistribution.py](ExponentialDistribution.py)
3. Generate a sequence of random variables with a Cauchy distribution (10,000 samples), with α = 3: [CauchyDistribution.py](CauchyDistribution.py)
4. Generate a sequence of random variables with a Gaussian distribution (10,000 samples) with mean µ = 2 and variance σ = 3: [GaussianDistribution.py](GaussianDistribution.py)

For each one: show the histogram, show the CDF (Cumulative Distribution Function) plot, and calculate the mean and variance of the generated random variable.
