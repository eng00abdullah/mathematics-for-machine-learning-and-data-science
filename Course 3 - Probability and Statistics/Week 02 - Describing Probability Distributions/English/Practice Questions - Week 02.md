# Practice Questions - Week 02

Try each one before opening the answer.

**Q1.** $X$ takes values 0, 1, 2 with probabilities 0.2, 0.5, 0.3. Find the mean, median and mode.

<details>
<summary>Answer</summary>

Mean $= 0(0.2) + 1(0.5) + 2(0.3) = 1.1$. Cumulative probability reaches 0.7 at 1, so the median is 1. The mode is 1 (probability 0.5, the largest). Mean slightly above median: mild right skew.
</details>

**Q2.** A game pays \$20 with probability 1/4 and \$0 otherwise. What is the fair price? If you pay \$6 per play, what is your expected net gain per play?

<details>
<summary>Answer</summary>

$E[X] = 20 \cdot \frac14 + 0 \cdot \frac34 = 5$, so the fair price is \$5. Paying \$6 gives expected net $5 - 6 = -1$ dollar per play.
</details>

**Q3.** For a fair die, compute $E[X^2]$ and $(E[X])^2$. Why are they different, and what is the difference called?

<details>
<summary>Answer</summary>

$E[X^2] = (1+4+9+16+25+36)/6 = 91/6 \approx 15.17$. $(E[X])^2 = 3.5^2 = 12.25$. Squaring first amplifies the large outcomes before averaging. The difference $91/6 - 49/4 = 35/12 \approx 2.92$ is the variance.
</details>

**Q4.** Die roll $X$, and $Y = 3X - 2$. Find $E[Y]$, $\mathrm{Var}(Y)$ and $\sigma_Y$.

<details>
<summary>Answer</summary>

$E[Y] = 3E[X] - 2 = 3(3.5) - 2 = 8.5$. $\mathrm{Var}(Y) = 9\mathrm{Var}(X) = 9 \cdot \frac{35}{12} = 26.25$. $\sigma_Y = \sqrt{26.25} \approx 5.12$, which is also $3\sigma_X = 3(1.708)$.
</details>

**Q5.** (a) Expected number of heads in 10 fair coin flips, without writing the binomial PMF. (b) 50 people get random name tags from a bag with all 50 names. Expected number who get their own name?

<details>
<summary>Answer</summary>

(a) Each flip is an indicator with expectation $1/2$; expectations add, so $10 \cdot \frac12 = 5$. (b) Each person matches with probability $1/50$; $50 \cdot \frac{1}{50} = 1$, same as for 3 people or 8 billion.
</details>

**Q6.** Game A: win or lose \$3 with probability 1/2 each. Game B: lose \$2 or win \$4 with probability 1/2 each. Compare means and variances.

<details>
<summary>Answer</summary>

$E[A] = 0$, $\mathrm{Var}(A) = \frac12(9) + \frac12(9) = 9$. $E[B] = 1$, deviations are $-3$ and $+3$, so $\mathrm{Var}(B) = 9$ too. B is A shifted by 1; shifting does not change variance.
</details>

**Q7.** Test scores are roughly normal with $\mu = 100$, $\sigma = 15$. What fraction of scores fall between 85 and 115? Between 70 and 130? What is the z-score of 145?

<details>
<summary>Answer</summary>

85 to 115 is $\mu \pm \sigma$: about 68.27%. 70 to 130 is $\mu \pm 2\sigma$: about 95.45%. $z = (145 - 100)/15 = 3$, three standard deviations above the mean — only about 0.135% of scores are higher.
</details>

**Q8.** $X \sim N(20, 3^2)$ and $Y \sim N(8, 4^2)$ are independent. Find the distribution of $X + Y$. Why is the standard deviation not $3 + 4 = 7$?

<details>
<summary>Answer</summary>

Mean $20 + 8 = 28$, variance $9 + 16 = 25$, so $X + Y \sim N(28, 25)$ with $\sigma = 5$. Variances of independent variables add; standard deviations do not, because the two deviations partly cancel.
</details>

**Q9.** A distribution has a long right tail (like incomes). What sign is its skewness, and how do mean and median compare? The lottery game of video 10 had skewness about $+9.85$ — what does the size tell you beyond the sign?

<details>
<summary>Answer</summary>

Positive skewness, and mean > median because the tail drags the mean right. A skewness near 10 is extreme: the standardized third moment is dominated by a rare far-right outcome (win \$99 with probability 1%), far beyond the mild skew of typical income data.
</details>

**Q10.** Software reports excess kurtosis 0 for one dataset and 96.01 for game 2 of video 11. What are the raw kurtoses, and what does each suggest about the tails?

<details>
<summary>Answer</summary>

Raw = excess + 3: so 3 and 99.01. Raw kurtosis 3 matches a normal distribution's tail weight. 99.01 means very thick tails relative to the variance — rare extreme outcomes dominate the fourth moment, as with game 2's $\pm10$ at probability $1/202$ each.
</details>

**Q11.** A dataset has $Q_1 = 10$, median $= 14$, $Q_3 = 30$. Find the IQR and the outlier fences. Is a value of 75 an outlier? Is the data skewed, and which way?

<details>
<summary>Answer</summary>

$\mathrm{IQR} = 20$. Fences: $10 - 1.5(20) = -20$ and $30 + 1.5(20) = 60$. 75 is beyond the upper fence, so it is plotted as an outlier. $Q_3 - \text{median} = 16$ against $\text{median} - Q_1 = 4$: the upper half is much more spread, so the data is right-skewed.
</details>

**Q12.** You plot data three ways. (a) The KDE with a tiny bandwidth is a row of spikes. (b) The violin plot has two fat parts. (c) The QQ plot curves away from the line, flat on the left and steep on the right. What does each tell you?

<details>
<summary>Answer</summary>

(a) Bandwidth too small — each point is its own bump; increase $h$. (b) The distribution is bimodal, probably two subgroups mixed together; a box plot would have hidden this. (c) Right-skewed data: a floor on the left and a long right tail, like the exponential example — not Gaussian.
</details>

**Q13.** From the children table: $P(\text{age } 9, \text{height } 49) = 0.3$, $P(\text{age } 9) = 0.4$, $P(\text{height } 50) = 0.2$, $P(\text{age } 9, \text{height } 50) = 0.1$. Find $P(\text{height } 49 \mid \text{age } 9)$ and $P(\text{age } 9 \mid \text{height } 50)$.

<details>
<summary>Answer</summary>

$P(49 \mid 9) = 0.3 / 0.4 = 0.75$. $P(9 \mid 50) = 0.1 / 0.2 = 0.5$. Conditioning direction matters: most 9-year-olds are 49 inches, but only half of the 50-inch children are 9 (the other is 10).
</details>

**Q14.** $\mathrm{Cov}(X, Y) = -12$, $\mathrm{Var}(X) = 9$, $\mathrm{Var}(Y) = 25$. Find the correlation and interpret it. A classmate says correlation 0 would prove independence — give a counterexample.

<details>
<summary>Answer</summary>

$\rho = -12 / (\sqrt9 \sqrt{25}) = -12/15 = -0.8$: strong negative linear relation. Counterexample: $X$ uniform on $\{-2,-1,0,1,2\}$, $Y = X^2$. Covariance is exactly 0, yet $Y$ is completely determined by $X$. Zero correlation rules out linear association only.
</details>
