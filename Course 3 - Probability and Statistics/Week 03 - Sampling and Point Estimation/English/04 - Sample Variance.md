# 04 - Sample Variance

Variance measures spread: average squared distance from the mean. Two datasets can share mean 160 and look completely different — points hugging the mean (small variance) or scattered far from it (large variance).

Population variance (Week 2):

$$\sigma^2 = \frac{1}{N}\sum_{i=1}^{N} (x_i - \mu)^2$$

Problem: with only a sample you know neither $\mu$ nor $N$. The natural first guess is to replace $N$ by $n$ and $\mu$ by $\bar{x}$:

$$\hat{\sigma}^2 = \frac{1}{n}\sum_{i=1}^{n} (x_i - \bar{x})^2$$

For the lecture's two 5-point datasets (both mean 160) this gives 1.7 for the tight one and 50.8 for the spread-out one. Sanity check for the second: points sit about 7 away from the mean on average, and $7^2 = 49 \approx 50.8$. Good.

## The catch: that formula is biased

Using $\bar{x}$ instead of $\mu$ makes the estimate systematically too small, because $\bar{x}$ is pulled toward the sample points themselves. An estimator that systematically over- or under-shoots its target is called **biased**.

Concrete proof with a hat game: three sheets numbered 1, 2, 3. Population mean $\mu = 2$, population variance:

$$\sigma^2 = \frac{(1-2)^2 + (2-2)^2 + (3-2)^2}{3} = \frac{2}{3} \approx 0.667$$

Draw twice with replacement ($n = 2$). There are 9 possible samples. Compute $\hat{\sigma}^2$ (divide by $n$) for each and average the 9 estimates: you get $1/3 \approx 0.333$ — exactly half the true $2/3$. Biased downward, as suspected.

Now divide by $n-1$ instead. The average of the 9 estimates becomes $2/3$ — spot on. That is the standard **sample variance**:

$$s^2 = \frac{1}{n-1}\sum_{i=1}^{n} (x_i - \bar{x})^2$$

Here are all 9 samples with both estimators (`week03_code.py` enumerates them):

![](../Charts/chart-sample-variance-bias.png)

## Details worth remembering

- $s^2$ is unbiased; $\hat{\sigma}^2$ (divide by $n$) is slightly biased but still appears in practice — notably MLE for a Gaussian divides by $n$, as we will see in lecture 11.
- For the lecture datasets, switching to $n-1$ moves 1.7 to 2.125 and 50.8 to 63.5 (multiply by $5/4$).
- The correction matters most for small $n$: dividing by 2 vs 3 is a big deal, dividing by 999 vs 1000 is not. If $n$ vs $n-1$ changes your conclusion, your real problem is a tiny sample.

> [!note] Slips in the transcript
> A few formulas got garbled in transcription: the new variable is $Y = (X-\mu)^2$ (not $x - \mu^2$), and "the difference between dividing by 1,999" should be dividing by 999 vs 1000. The math above is the corrected version.
