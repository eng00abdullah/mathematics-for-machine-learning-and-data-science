# Neural networks and matrices

This video puts the week together: a simple neural network is a matrix product plus a check.

## A spam classifier

Suppose the words "lottery" and "win" are good spam indicators. Give each word a score, score an email by adding the scores of its words (with repetition), and call it spam if the total beats a threshold. For example, with scores $3$ for lottery and $2$ for win, "win, win the lottery" scores $2 + 2 + 3 = 7$.

The quiz asks for scores and a threshold that classify every email in the table correctly. One answer that works: both words score $1$, threshold $1.5$. So the score of an email is just (count of lottery) + (count of win), and it is spam when that is more than $1.5$.

Two rows are named in the lecture: an email with lottery twice and win once scores $2 + 1 = 3 > 1.5$, so spam. An email with win once and no lottery scores $1 < 1.5$, so not spam. (The full table is only shown on screen.)

## The geometry

Plot emails with lottery count on the horizontal axis and win count on the vertical. The line

$$x + y = 1.5$$

separates spam from non-spam. This is a linear classifier, and it is the simplest possible neural network: one layer. The picture shows the line, the two regions, and the example points (the four corners are the AND example below).

![](../Charts/chart-spam-classifier.png)

## As a matrix product

Stack the emails as rows of a data matrix and the scores as a column vector $(1, 1)$. Then one matrix-vector product gives every email's score at once, and you compare each score with the threshold. With more words, the matrix just gets wider and the weight vector longer — nothing else changes.

## Threshold vs bias

"Score bigger than $1.5$" is the same as "score $- 1.5$ bigger than $0$". The $-1.5$ is called the bias, $b$. To fold it into the matrix product, add a column of ones to the data and put $b$ in the weight vector. Bigger networks usually use the bias form.

## The AND perceptron

The same classifier also computes the AND operator. Inputs $(0,0), (0,1), (1,0), (1,1)$ with weights $(1,1)$ and bias $-1.5$ give scores $-1.5, -0.5, -0.5, 0.5$, so only $(1,1)$ comes out positive — exactly AND.

> Note: the transcript calls this the "end operator". It is the **AND** operator.

In diagram form this is a perceptron: inputs $x$ and $y$, weights on the edges, bias $b$, then an activation function that outputs $1$ if $w \cdot x + b \geq 0$ and $0$ otherwise.

The diagram shows that perceptron with the AND weights and bias.

![](../Charts/chart-perceptron.png)

So one neuron is: dot product, plus bias, then activation. A full network stacks many of these, which is why matrix multiplication is the core operation.

```python
import numpy as np
emails = np.array([[2, 1], [0, 1]])      # [lottery, win] counts
weights = np.array([1.0, 1.0])
scores = emails @ weights                # [3. 1.]
scores > 1.5                             # [True False]
scores - 1.5 > 0                         # same, using bias b = -1.5

and_inputs = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
(and_inputs @ weights - 1.5 > 0).astype(int)   # [0 0 0 1] = AND
```
