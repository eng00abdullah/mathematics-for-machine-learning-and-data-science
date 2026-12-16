# 04 - Sum of expectations

Flip a coin and win \$1 for heads, then roll a die and win the amount rolled. The coin part $X_{\text{coin}}$ has expectation $1/2$, the die part $X_{\text{dice}}$ has expectation $3.5$, so together you expect

$$E[X_{\text{coin}} + X_{\text{dice}}] = 0.5 + 3.5 = 4 \text{ dollars}$$

In general, for any two random variables:

$$E[X + Y] = E[X] + E[Y]$$

and the same for a sum of $n$ variables. This holds **always** — the variables do not need to be independent, and it does not matter what their distributions are. That makes it a very powerful tool for problems that look impossible head-on.

## The matching-names problem

Put the names of all 8 billion people in a bag, hand one name back to each person at random. How many people do you expect to get their own name? The answer is **1**.

Small case first, 3 people (Aisha, Beto, Cameron). There are $3! = 6$ assignments, with match counts 3, 1, 1, 0, 0, 1. The average is $(3+1+1+0+0+1)/6 = 1$.

Now the trick with sums of expectations. Let $A$ be 1 if Aisha gets her own name and 0 otherwise, and define $B$, $C$ the same way. The total number of matches is $A + B + C$. Each person gets their own name with probability $1/3$, so $E[A] = E[B] = E[C] = 1/3$, and

$$E[\text{matches}] = \tfrac13 + \tfrac13 + \tfrac13 = 1$$

For $n$ people each indicator has expectation $1/n$, and there are $n$ of them: $n \cdot \frac1n = 1$, whether $n$ is 3 or 8 billion. The indicators are definitely not independent (if Aisha gets her name, the others' chances change), and it does not matter.

`week02_code.py` simulates $n = 100$ people over 20000 trials and gets a mean of 0.9944 matches, close to the theoretical 1.

This pattern — write a count as a sum of 0/1 indicators, then add expectations — is one of the most useful tricks in probability. It is also how you get $E[\text{Binomial}(n, p)] = np$: each trial is an indicator with expectation $p$.
