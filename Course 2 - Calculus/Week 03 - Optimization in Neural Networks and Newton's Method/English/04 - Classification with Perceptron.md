# 04 - Classification with Perceptron

A perceptron can also do **binary classification** — you only change the activation function. Everything else stays similar, with one small complication.

## Alien sentiment

The example from earlier in the course: an alien language with two words, "aack" and "beep". Four sentences, with moods happy or sad. Counting word occurrences gives the dataset:

| Sentence | $x_1$ = "aack" count | $x_2$ = "beep" count | Mood |
|---|---|---|---|
| 1 | 3 | 0 | happy |
| 2 | 0 | 2 | sad |
| 3 | 1 | 3 | sad |
| 4 | 2 | 1 | happy |

Plotted, the happy points sit bottom-right and the sad points top-left. The perceptron's job is to place a line separating the happy zone from the sad zone, so new sentences can be classified by which side they fall on.

## Same sum, new output

The inside is the same as regression: weights $w_1, w_2$ for importance (a happy-correlated word gets a large weight, an irrelevant word a small one, a sad word a negative one), plus bias $b$:

$$z = w_1 x_1 + w_2 x_2 + b$$

But $z$ is any number on the number line — $-1{,}000{,}000$, $7{,}000$, whatever. For regression that is fine (a price is any number), but here the answer should be 1 for happy and 0 for sad. So $z$ goes through an **activation function**, the **sigmoid** $\sigma(z)$, which crunches the whole number line into the interval $(0, 1)$:

$$\hat{y} = \sigma(z) = \frac{1}{1 + e^{-z}}$$

> Correction: in this video the formula is spoken as "1 over 1 plus $e$ to the $z$" — the minus sign is missing. It is $e^{-z}$, as the next video states correctly. With $e^{+z}$ the function would decrease instead of increase, and big positive $z$ would give $\hat{y}$ near 0, the opposite of what we want.

The output reads as a probability: $\hat{y} = 0.9$ means the model thinks the sentence is happy, $0.01$ means pretty sad, $0.5$ means it does not know.

The chart below shows the four sentences and the boundary of a perceptron trained on them (the training itself is videos 06–07; `week03_code.py` does it in 1000 gradient steps and classifies all four correctly). Note the boundary is one straight line — remember this limitation, it is why neural networks exist.

![](../Charts/chart-classification-boundary.png)

Next video: the sigmoid in detail, especially its derivative.
