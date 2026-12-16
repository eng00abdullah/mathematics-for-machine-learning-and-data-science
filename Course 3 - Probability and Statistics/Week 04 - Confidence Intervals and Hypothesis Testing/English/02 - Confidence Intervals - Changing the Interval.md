# 02 - Confidence Intervals - Changing the Interval

Two knobs control a confidence interval: the sample size $n$ and the confidence level. This video turns each one separately.

## Bigger sample, narrower interval

The sampling distribution of $\bar{X}$ always has mean $\mu$, whatever $n$ is. Its standard deviation does depend on $n$:

$$\sigma_{\bar{X}} = \frac{\sigma}{\sqrt{n}}$$

With $n = 1$ this is just $\sigma$. With $n = 2$ it is $\sigma/\sqrt{2}$, so the curve gets taller and skinnier around the same centre. Sample means concentrate closer to $\mu$, so a smaller margin of error already captures 95% of them. The interval shrinks while the confidence level stays at 95% — a more precise estimate for free, paid for with more data.

Concretely, with $\sigma = 25$ cm at 95% confidence the margin of error is about 49.0 cm at $n = 1$, 34.6 cm at $n = 2$, 15.5 cm at $n = 10$, and 7.0 cm at $n = 49$ (numbers from `week04_code.py`). Note the $\sqrt{n}$: quadrupling the sample only halves the margin of error.

## Higher confidence, wider interval

Now fix $n$ and lower the confidence level to 70%. The distribution of $\bar{X}$ does not change at all — only your margin of error shrinks, because now $\bar{x}$ only needs to fall inside it 70% of the time. Intervals built this way contain $\mu$ 70% of the time and miss 30% of the time, not because the samples got worse, but because you chose a smaller search distance. This is the lost-key trade-off from the last video.

The chart below shows the interval width for the Statistopia numbers ($\bar{x} = 170$, $\sigma = 25$, $n = 49$) as the confidence level rises: width 7.4 cm at 70%, 11.7 cm at 90%, 14.0 cm at 95%, 18.4 cm at 99%.

![](../Charts/chart-ci-width-confidence.png)

## Summary of the trade-offs

- An interval has two ingredients: a random $\bar{x}$ and a margin of error added on both sides, so the interval itself is random.
- The confidence level is the long-run rate at which intervals built this way contain $\mu$. 95% is standard; below 90% is rare.
- You cannot have high confidence and a narrow interval for free. The honest way to narrow the interval is more data; the cheap way is accepting lower confidence.

Next video: actually calculating the margin of error.
