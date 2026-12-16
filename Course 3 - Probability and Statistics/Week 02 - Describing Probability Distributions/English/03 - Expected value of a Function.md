# 03 - Expected value of a Function

Sometimes you do not want $E[X]$ but $E[X^2]$, $E[X^3]$, or the expected value of some other function $g(X)$. The recipe barely changes: replace $x$ with $g(x)$ and keep the same probabilities.

$$E[g(X)] = \sum_x g(x)\, p(x)$$

## Example: square of a die roll

Roll a fair die and get paid the square of the roll: 1, 4, 9, 16, 25 or 36, each with probability $1/6$. The fair price is the average of the payoffs:

$$E[X^2] = \frac{1 + 4 + 9 + 16 + 25 + 36}{6} = \frac{91}{6} \approx 15.17$$

Note this is not $(E[X])^2 = 3.5^2 = 12.25$. Squaring first and then averaging gives a bigger number than averaging first and then squaring. That gap comes back as the variance in video 05.

## Linearity: E[aX + b] = aE[X] + b

New game: you get twice the roll, but the game costs \$5 to play, so your net winnings are $Y = 2X - 5$, taking values $-3, -1, 1, 3, 5, 7$. Their average is

$$E[Y] = \frac{-3 -1 + 1 + 3 + 5 + 7}{6} = \frac{12}{6} = 2$$

And indeed $2E[X] - 5 = 2(3.5) - 5 = 2$. In general, for any constants $a$ and $b$ and any distribution of $X$:

$$E[aX + b] = aE[X] + b$$

Expectation is a **linear operator**. Two special cases worth remembering:

- $E[aX] = aE[X]$ — constants factor out.
- $E[b] = b$ — the expected value of a constant is the constant.

> Correction: in this video the winnings list and the average are garbled in the transcript (it reads out values ending in 2 and an average of $-0.5$). For $Y = 2X - 5$ the values are $-3, -1, 1, 3, 5, 7$ and the average is $2$, which is also what video 05 uses for the same game. The transcript also reads the constant $a$ as "8" a few times.
