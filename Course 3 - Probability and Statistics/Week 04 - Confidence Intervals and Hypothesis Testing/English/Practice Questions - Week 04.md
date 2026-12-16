# Practice Questions - Week 04

Try each one before opening the answer.

**Q1.** A sample of $n = 100$ gives $\bar{x} = 50$, and $\sigma = 10$ is known. Build a 95% confidence interval for $\mu$.

<details>
<summary>Answer</summary>

SE $= 10/\sqrt{100} = 1$. MOE $= 1.96 \times 1 = 1.96$. CI $= 50 \pm 1.96 = (48.04,\ 51.96)$.
</details>

**Q2.** Same data as Q1, but 99% confidence. What changes and by how much?

<details>
<summary>Answer</summary>

Only the critical value: $z_{0.995} = 2.576$ instead of 1.960. MOE $= 2.576$, CI $= (47.42,\ 52.58)$. Higher confidence, wider interval — same $\bar{x}$, same SE.
</details>

**Q3.** With $\sigma = 10$, how large must $n$ be for a 95% margin of error of at most 2?

<details>
<summary>Answer</summary>

$n \ge (1.96 \times 10 / 2)^2 = (9.8)^2 = 96.04$, so $n = 97$ (round up).
</details>

**Q4.** In a survey, 40 of 200 people say yes. Build a 95% confidence interval for the population proportion.

<details>
<summary>Answer</summary>

$\hat{p} = 0.20$. SE $= \sqrt{0.2 \times 0.8 / 200} \approx 0.0283$. MOE $= 1.96 \times 0.0283 \approx 0.055$. CI $\approx (0.145,\ 0.255)$.
</details>

**Q5.** A report says: "The 95% confidence interval is (48, 52), so there is a 95% probability the true mean is between 48 and 52." What is wrong, and how should it be said?

<details>
<summary>Answer</summary>

$\mu$ is fixed, not random, so it is either in (48, 52) or not — no probability attaches to it. Correct version: intervals built by this method contain $\mu$ 95% of the time; we are 95% confident this one does.
</details>

**Q6.** A sample of $n = 16$ gives $\bar{x} = 50$ and $s = 12$, with $\sigma$ unknown. Build a 95% confidence interval. Why is it wider than a z-interval would be?

<details>
<summary>Answer</summary>

Use t with df $= 15$: $t_{0.975,15} = 2.131$. SE $= 12/\sqrt{16} = 3$. MOE $= 2.131 \times 3 \approx 6.39$. CI $\approx (43.61,\ 56.39)$. Wider because $2.131 > 1.960$: estimating $\sigma$ by $s$ adds uncertainty, which the fatter t tails price in.
</details>

**Q7.** A new drug is claimed to lower blood pressure. The current standard treatment gives a mean reduction of $\mu_0$. State $H_0$ and $H_1$ if you want to prove the new drug is better, and say which tail the test is.

<details>
<summary>Answer</summary>

Let $\mu$ be the new drug's mean reduction. $H_0: \mu = \mu_0$ (no improvement, the safe default), $H_1: \mu > \mu_0$ (bigger reduction). Right-tailed, because $H_1$ is above $H_0$. The claim to prove goes in $H_1$.
</details>

**Q8.** For the spam filter ($H_0$ = ham), a colleague says Type I errors are the cheap ones because "spam in the inbox is only annoying". Correct them.

<details>
<summary>Answer</summary>

Backwards. Type I = reject $H_0$ when true = good email sent to the spam box, possibly lost forever. Spam in the inbox is Type II (fail to reject $H_0$ when the email really is spam). That is why $\alpha$, the Type I rate, is kept small.
</details>

**Q9.** Test $H_0: \mu = 100$ vs $H_1: \mu > 100$ with $\sigma = 15$, $n = 36$, $\bar{x} = 104$, $\alpha = 0.05$. Compute $z$ and the p-value, and decide. What if the test were two-tailed?

<details>
<summary>Answer</summary>

SE $= 15/\sqrt{36} = 2.5$. $z = (104-100)/2.5 = 1.6$. Right-tailed $p = P(Z > 1.6) \approx 0.0548 > 0.05$: do not reject $H_0$ (close, but not enough). Two-tailed $p \approx 0.1096$: also do not reject.
</details>

**Q10.** For the test in Q9, find the critical value at $\alpha = 0.05$ and restate the decision rule. Does it agree with Q9?

<details>
<summary>Answer</summary>

$k_{0.05} = 100 + 1.645 \times 2.5 \approx 104.11$. Rule: reject $H_0$ if $\bar{x} > 104.11$. Observed $\bar{x} = 104 < 104.11$, so do not reject — same conclusion, as it must be.
</details>

**Q11.** For the Q9/Q10 test, suppose the true mean is actually $\mu = 105$. Find $\beta$ and the power.

<details>
<summary>Answer</summary>

Failing to reject means $\bar{x} \le 104.11$ when $\bar{X} \sim N(105, 2.5^2)$. Standardising: $(104.11-105)/2.5 \approx -0.36$, so $\beta = P(Z \le -0.36) \approx 0.361$ and power $= 1 - \beta \approx 0.639$. Even with a real effect of 5, this test misses it about 36% of the time.
</details>

**Q12.** One-sample t-test: $H_0: \mu = 20$, $H_1: \mu > 20$, $n = 9$, $\bar{x} = 23$, $s = 6$, $\alpha = 0.05$. Compute $t$, the degrees of freedom, and decide (right-tailed p-value $\approx 0.086$).

<details>
<summary>Answer</summary>

$t = (23-20)/(6/\sqrt{9}) = 3/2 = 1.5$, df $= 8$. $p \approx 0.086 > 0.05$: do not reject $H_0$. Not enough evidence that $\mu > 20$ — which is not proof that $\mu = 20$.
</details>

**Q13.** Two independent groups: A has $n = 12$, mean 30, $s = 4$; B has $n = 12$, mean 27, $s = 5$. Test $H_1: \mu_A > \mu_B$ at $\alpha = 0.05$. Compute the Welch t statistic (df $\approx 21.0$, right-tailed p $\approx 0.060$) and decide.

<details>
<summary>Answer</summary>

SE of difference $= \sqrt{4^2/12 + 5^2/12} = \sqrt{41/12} \approx 1.848$. $t = (30-27)/1.848 \approx 1.623$. $p \approx 0.060 > 0.05$: do not reject $H_0$. A 3-point gap with these spreads and sample sizes is not quite convincing.
</details>

**Q14.** A/B test: A converts 30 of 100, B converts 45 of 100. Test $H_1: p_B > p_A$ at $\alpha = 0.05$ using the pooled proportion.

<details>
<summary>Answer</summary>

$\hat{p}_A = 0.30$, $\hat{p}_B = 0.45$, pooled $\hat{p} = 75/200 = 0.375$. SE $= \sqrt{0.375 \times 0.625 \times (1/100 + 1/100)} \approx 0.0685$. $z = (0.30-0.45)/0.0685 \approx -2.191$ (A minus B, so left-tailed). $p = P(Z < -2.191) \approx 0.014 < 0.05$: reject $H_0$ — this time there is real evidence B converts better. Compare with the lecture example, where B had only 20 users and p was 0.091.
</details>
