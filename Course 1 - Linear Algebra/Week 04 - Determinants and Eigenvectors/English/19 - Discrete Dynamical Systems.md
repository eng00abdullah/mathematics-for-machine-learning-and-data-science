# Discrete Dynamical Systems

A discrete dynamical system is a state vector updated by the same matrix over and over: $x_{k+1} = P x_k$. The lecture example is weather, and the assignment applies the same idea to how people navigate web pages.

## Markov matrix

States: sunny, cloudy, rainy. Each column of $P$ gives tomorrow's probabilities given today's weather, so columns are non-negative and sum to 1. Such a matrix is a Markov matrix (transition matrix).

$$P = \begin{pmatrix} 0.80 & 0.45 & 0.30 \\ 0.15 & 0.35 & 0.40 \\ 0.05 & 0.20 & 0.30 \end{pmatrix}$$

Read the first column as: if today is sunny, tomorrow is sunny with probability 0.80, cloudy 0.15, rainy 0.05.

Start cloudy for sure, $x_0 = (0,1,0)$. Then $x_1 = P x_0$ is just the second column, $(0.45, 0.35, 0.20)$. Keep multiplying:

- $x_2 = (0.5775,\ 0.27,\ 0.1525)$
- $x_3 = (0.6293,\ 0.2421,\ 0.1286)$
- $x_6 \approx (0.6639,\ 0.2237,\ 0.1124)$
- $x_{10} \approx (0.6666,\ 0.2223,\ 0.1112)$

The state stops changing. The limit is the equilibrium vector, and it satisfies $P x = 1 \cdot x$: an eigenvector with eigenvalue 1. Here it is exactly $\left(\frac{2}{3}, \frac{2}{9}, \frac{1}{9}\right) \approx (0.6667, 0.2222, 0.1111)$, the long-run probabilities of each weather. You can verify $P x = x$ directly, and `week04_code.py` does.

This chart shows the three probabilities settling onto their equilibrium values.

![](../Charts/chart-markov-convergence.png)

> Note: the lecture's $x_2$ is printed as $(0.5575, 0.27, 0.01525)$, which does not even sum to 1. The correct values are $(0.5775, 0.27, 0.1525)$ as above; the later values in the lecture ($x_3$ onwards) match the corrected calculation. Also, $P x$ is a matrix-vector product, not a dot product.

> Note: "no matter the initial state, you reach the same equilibrium" is true for this matrix, but not for every Markov matrix. The identity matrix never moves at all, and a swap matrix $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ bounces back and forth forever. You need the chain to be regular (some power of $P$ has all entries positive), which holds here since every entry of $P$ is already positive. Eigenvalue 1 always exists for a Markov matrix; the other eigenvalues here are about 0.42 and 0.03, and because they are smaller than 1 in absolute value, their contributions die out, which is why the system settles.

This wraps up Week 4: a graded quiz on the week's topics, and a programming assignment using eigenvectors for web-page traffic and PCA on cat images, with a short ungraded lab to prepare.
