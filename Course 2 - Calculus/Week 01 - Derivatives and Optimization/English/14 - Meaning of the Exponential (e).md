# 14 - Meaning of the Exponential (e)

Euler's number $e \approx 2.71828182\ldots$ is irrational (the decimals never terminate). One definition: $e$ is the limit of $\left(1 + \frac{1}{n}\right)^n$ as $n$ grows:

| $n$ | $(1+1/n)^n$ |
|---|---|
| 1 | 2 |
| 10 | 2.594 |
| 100 | 2.705 |
| 1000 | 2.717 |
| $\infty$ | $e = 2.71828\ldots$ |

Its famous property, proved next video: $f(x) = e^x$ is its own derivative, $f'(x) = e^x$. That is why $e$ shows up all over science, statistics and probability.

## The bank story (compound interest)

You have \$1 and banks offer 100% yearly interest, split into pieces:

- **Bank 1**: 100% once a year. After a year: $1 + 1 = \$2 = (1+1)^1$.
- **Bank 2**: 50% every six months. $\$1 \to \$1.50 \to \$2.25 = (1 + 1/2)^2$. Better, because the interest itself earns interest.
- **Bank 3**: $1/3$ three times a year. $\$1 \to \$1.33 \to \$1.77 \to \$2.37 = (1+1/3)^3$. Better still.

After 4 years the gap is dramatic: bank 1 gives \$16, bank 2 gives \$25.63, bank 3 gives \$31.57. (All verified in `week01_code.py`.)

In general **bank $n$** pays $1/n$ of your money, $n$ times a year: after $k$ intervals you have $(1+1/n)^k$, and after the full year $(1+1/n)^n$. Bank 12 (monthly) gives \$2.61; bank 365 (daily) gives \$2.7145. **Bank infinity** pays an infinitesimal amount every instant, and the limit of all these numbers is $e$. So $e$ is what \$1 becomes after a year of continuous compounding at 100%.

The chart below shows $(1+1/n)^n$ climbing toward $e$.

![](../Charts/chart-compounding-e.png)

> Transcript slips: "in one year, you're going to have \$8 plus a half of that" (bank 2) is garbled — it is $1.5 + 0.75 = 2.25$; "$(1+1/3)^3$ becomes 237" should be 2.37; and $e$ is once read as 2.7182812.
