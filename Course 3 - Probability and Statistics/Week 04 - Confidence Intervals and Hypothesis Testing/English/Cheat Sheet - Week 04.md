# Cheat Sheet - Week 04: Confidence Intervals and Hypothesis Testing

## Confidence interval for a mean

$$\bar{x} \pm (\text{critical value}) \times (\text{standard error}), \qquad \text{SE} = \frac{\sigma}{\sqrt{n}} \text{ or } \frac{s}{\sqrt{n}}$$

| Situation | Critical value | Standard error |
|---|---|---|
| $\sigma$ known | $z_{1-\alpha/2}$ | $\sigma/\sqrt{n}$ |
| $\sigma$ unknown | $t_{1-\alpha/2,\,n-1}$ | $s/\sqrt{n}$ |

Confidence level $= 1 - \alpha$. Critical values: 90% → $z = 1.645$, 95% → $z = 1.960$, 99% → $z = 2.576$. t critical values (95%): df 1 → 12.706, df 5 → 2.571, df 9 → 2.262, df 10 → 2.228, df 30 → 2.042, df $\infty$ → 1.960.

Wider interval: higher confidence, bigger $\sigma$/$s$, smaller $n$. MOE shrinks like $1/\sqrt{n}$ — halve it by quadrupling $n$.

## Sample size for a target margin of error

$$n \ge \left(\frac{z_{1-\alpha/2}\,\sigma}{\text{MOE}}\right)^2 \qquad \text{(round up)}$$

## Confidence interval for a proportion

$$\hat{p} \pm z_{1-\alpha/2}\sqrt{\frac{\hat{p}(1-\hat{p})}{n}}$$

Rough check: $n\hat{p}$ and $n(1-\hat{p})$ both at least about 10.

## Interpretation (do not mix these up)

- Correct: "95% of intervals built this way contain $\mu$." Confidence = success rate of the recipe.
- Wrong: "There is a 95% probability $\mu$ is in this interval." $\mu$ is fixed; the interval is the random part.
- Wrong: "p-value = probability $H_0$ is true." p-value assumes $H_0$ true.
- Wrong: "Do not reject $H_0$" = "$H_0$ is proved." It only means not enough evidence.

## Hypothesis testing

$H_0$ = baseline / safe default. $H_1$ = claim you want to establish. Hypotheses are about population parameters, not samples. Decide the tail from the question, before seeing data.

| Test | $H_1$ | Reject $H_0$ when | p-value |
|---|---|---|---|
| Right-tailed | $\mu > \mu_0$ | statistic large | $P(T > t_{obs} \mid H_0)$ |
| Left-tailed | $\mu < \mu_0$ | statistic small | $P(T < t_{obs} \mid H_0)$ |
| Two-tailed | $\mu \ne \mu_0$ | statistic far either way | $P(|T| > |t_{obs}| \mid H_0)$ |

Decision: $p < \alpha$ → reject $H_0$; $p > \alpha$ → do not reject. Critical value $k_\alpha$ = threshold whose p-value is exactly $\alpha$; same decision, fixable in advance.

## Errors and power

|  | $H_0$ true | $H_1$ true |
|---|---|---|
| Reject $H_0$ | Type I (false positive), prob. $\alpha$ | Correct, prob. power $= 1-\beta$ |
| Do not reject | Correct | Type II (false negative), prob. $\beta$ |

$\alpha$ = significance level, chosen by you (0.05, 0.01). $\beta$ and power depend on the true parameter value. Fixed $n$: smaller $\alpha$ → bigger $\beta$. More data shrinks both.

## Test statistics

$$z = \frac{\bar{x} - \mu_0}{\sigma/\sqrt{n}} \ (\sigma \text{ known}), \qquad t = \frac{\bar{x} - \mu_0}{s/\sqrt{n}} \sim t_{\,n-1} \ (\sigma \text{ unknown})$$

Two independent samples (Welch): $\;t = \dfrac{\bar{x}-\bar{y}}{\sqrt{s_x^2/n_x + s_y^2/n_y}}$, df from Welch–Satterthwaite (software).

Paired: differences $D_i = X_i - Y_i$, then one-sample t on $\bar{D}$ with $n-1$ df. $H_0: \mu_D = 0$.

A/B test, proportions (pooled under $H_0$): $\;\hat{p} = \dfrac{x_A+x_B}{n_A+n_B}$, $\;z = \dfrac{\hat{p}_A-\hat{p}_B}{\sqrt{\hat{p}(1-\hat{p})(1/n_A+1/n_B)}}$.

## Numbers to remember from the lectures

- Statistopia: $\bar{x}=170$, $\sigma=25$, $n=49$ → MOE $=7$, 95% CI $(163, 177)$ cm. MOE 3 cm needs $n=267$.
- Cars: 24/30, $\hat{p}=0.80$ → MOE $\approx 0.143$, 95% CI $(0.657, 0.943)$.
- Heights z-test: $\mu_0=66.7$, $\sigma=3$, $n=10$, $\bar{x}=68.442$ → $z\approx1.836$, right p $\approx0.0332$, two-tailed p $\approx0.0663$. Critical values 68.26 ($\alpha=0.05$), 68.91 ($\alpha=0.01$).
- Power at true $\mu=70$, $\alpha=0.05$: $\beta\approx0.033$, power $\approx0.967$. At $\mu=68$: power $\approx0.392$.
- Heights t-test ($s=3.113$): $t\approx1.770$, df 9, right p $\approx0.0553$ — do not reject at 0.05.
- US vs Argentina: diff 2.493, $t\approx1.745$, df $\approx16.8$, right p $\approx0.0496$, two-tailed p $\approx0.0992$.
- Paired weight loss: $\bar{D}=1.09$, $s_D=1.485$, $n=10$ → $t\approx2.321$, p $\approx0.0227$.
- A/B means: A \$50 ($n=80$, $s=10$), B \$55 ($n=20$, $s=15$) → $t\approx-1.414$, df $\approx23.4$, p $\approx0.085$, do not reject.
- A/B conversion: A 20/80, B 8/20, pooled $\hat{p}=0.28$ → $z\approx-1.336$, p $\approx0.091$, do not reject.
