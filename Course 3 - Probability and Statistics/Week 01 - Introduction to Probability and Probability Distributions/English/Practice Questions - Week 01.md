# Practice Questions - Week 01

Try each one before opening the answer.

**Q1.** $P(A) = 0.45$, $P(B) = 0.35$, $P(A \cap B) = 0.2$. Find $P(A \cup B)$ and $P(\text{neither A nor B})$. Would plain addition $0.45 + 0.35$ be right?

<details>
<summary>Answer</summary>

$P(A \cup B) = 0.45 + 0.35 - 0.2 = 0.6$. Neither is the complement: $1 - 0.6 = 0.4$. Plain addition double-counts the overlap $0.2$; it only works for disjoint events.
</details>

**Q2.** In a group of 30 people, $P(\text{no shared birthday}) \approx 0.294$. What is $P(\text{at least one shared birthday})$, and why is it so high when 30 is much less than 365?

<details>
<summary>Answer</summary>

Complement: $1 - 0.294 = 0.706$. Any pair counts, not just pairs with you: 30 people make $\binom{30}{2} = 435$ pairs, each a chance to match. Already at 23 people the match probability passes 0.5 (0.507).
</details>

**Q3.** Two dice. Find $P(\text{sum} = 8)$ and $P(\text{sum} = 8 \mid \text{first die} = 3)$.

<details>
<summary>Answer</summary>

Sum 8 pairs: $(2,6),(3,5),(4,4),(5,3),(6,2)$, so $5/36 \approx 0.139$. Given first die 3, only the row $(3,1)\dots(3,6)$ remains and one cell, $(3,5)$, sums to 8: $1/6 \approx 0.167$. Conditioning shrank the sample space from 36 to 6.
</details>

**Q4.** Soccer/shoes tree from lecture 11: $P(S) = 0.4$, $P(\text{shoes} \mid S) = 0.8$, $P(\text{shoes} \mid S') = 0.5$. Find $P(\text{shoes})$ and $P(S \mid \text{shoes})$.

<details>
<summary>Answer</summary>

$P(\text{shoes}) = 0.4 \times 0.8 + 0.6 \times 0.5 = 0.32 + 0.30 = 0.62$. Then $P(S \mid \text{shoes}) = P(S \cap \text{shoes})/P(\text{shoes}) = 0.32/0.62 \approx 0.516$. Seeing shoes raises soccer from 0.4 to about 0.52 — Bayes theorem in tree form.
</details>

**Q5.** A disease affects 1 in 1,000 people. A test is 99% accurate both ways. You test positive. Compute $P(\text{sick} \mid \text{positive})$ and compare with the lecture's 1-in-10,000 version (0.0098).

<details>
<summary>Answer</summary>

$\frac{0.001 \times 0.99}{0.001 \times 0.99 + 0.999 \times 0.01} = \frac{0.00099}{0.01098} \approx 0.090$. Ten times more common disease, roughly ten times higher posterior — but still only 9%. Base rate dominates.
</details>

**Q6.** Spam prior $P(\text{spam}) = 0.3$. A word appears in 60% of spam and 10% of ham. Email contains the word: $P(\text{spam} \mid \text{word}) = ?$

<details>
<summary>Answer</summary>

$\frac{0.3 \times 0.6}{0.3 \times 0.6 + 0.7 \times 0.1} = \frac{0.18}{0.25} = 0.72$.
</details>

**Q7.** Six fair coin tosses, $X$ = number of heads. Find $P(X = 2)$ and $P(X \ge 5)$.

<details>
<summary>Answer</summary>

$P(X=2) = \binom{6}{2}(1/2)^6 = 15/64 \approx 0.234$. $P(X \ge 5) = P(X=5) + P(X=6) = (6 + 1)/64 = 7/64 \approx 0.109$.
</details>

**Q8.** A die is rolled 5 times. What is the probability of exactly three 1s? Name the distribution and parameters.

<details>
<summary>Answer</summary>

Success = rolling a 1, $p = 1/6$, so $X \sim \text{Binomial}(5, 1/6)$ (die as biased coin). $P(X=3) = \binom{5}{3}(1/6)^3(5/6)^2 \approx 0.0322$, matching `week01_code.py`.
</details>

**Q9.** Which is Bernoulli and which is Binomial, with parameters? (a) Is this patient sick? (b) How many of 50 patients are sick, each with probability 0.1 independently?

<details>
<summary>Answer</summary>

(a) Bernoulli$(0.1)$ if the sick probability is 0.1 — one trial, $X \in \{0,1\}$. (b) Binomial$(50, 0.1)$ — sum of 50 independent Bernoulli trials, mean $np = 5$.
</details>

**Q10.** Wait time $T \sim \text{Uniform}(0, 10)$ minutes. PDF height? $P(3 \le T \le 7)$? $F_T(7)$?

<details>
<summary>Answer</summary>

Height $1/(10-0) = 0.1$. $P(3 \le T \le 7) = 4 \times 0.1 = 0.4$ (area). $F_T(7) = (7-0)/10 = 0.7$.
</details>

**Q11.** For a continuous variable, why is $P(X = 2) = 0$ even when 2 is a typical value? Can a PDF value exceed 1? Give an example.

<details>
<summary>Answer</summary>

Probability is area under the PDF; a single point is a line segment with zero width, hence zero area. Yes, density can exceed 1: Uniform$(0, 0.5)$ has height $1/0.5 = 2$, and e.g. $P(0 \le X \le 0.25) = 0.25 \times 2 = 0.5 \le 1$. Only areas are probabilities.
</details>

**Q12.** A CDF has $F(2) = 0.8$ and $F(5) = 0.95$. Find $P(X \le 2)$, $P(2 < X \le 5)$, $P(X > 5)$. If $X$ is discrete and $F$ jumps from 0.7 to 0.8 at $x = 2$, what is $P(X = 2)$?

<details>
<summary>Answer</summary>

$P(X \le 2) = 0.8$. $P(2 < X \le 5) = F(5) - F(2) = 0.15$. $P(X > 5) = 1 - 0.95 = 0.05$. Jump height is the point mass: $P(X = 2) = 0.8 - 0.7 = 0.1$.
</details>

**Q13.** $X \sim \mathcal{N}(100, 15^2)$. Standardize $x = 130$ and estimate $P(X \le 130)$. What fraction lies between 85 and 115?

<details>
<summary>Answer</summary>

$z = (130 - 100)/15 = 2$, so $P(X \le 130) = P(Z \le 2) \approx 0.977$. 85 to 115 is $\mu \pm 1\sigma$: about 68.27%.
</details>

**Q14.** Colors: green 0.3, blue 0.5, orange 0.2. You draw $u = 0.65$ uniformly from $[0,1)$. Which color, and why? In 1,000 draws, about how many of each color do you expect? How does the same idea sample a normal variable?

<details>
<summary>Answer</summary>

Stacked intervals: green $[0, 0.3)$, blue $[0.3, 0.8)$, orange $[0.8, 1)$. $0.65$ lands in blue. Expected counts: about 300 green, 500 blue, 200 orange (approximately, not exactly). For a normal, use the inverse CDF: $x = F^{-1}(u)$ with $u$ uniform — steep CDF regions (high density) get hit more often.
</details>
