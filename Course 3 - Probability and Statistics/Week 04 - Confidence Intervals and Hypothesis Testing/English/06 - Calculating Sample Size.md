# 06 - Calculating Sample Size

Same Statistopia setup, but now run the margin-of-error formula backwards: how large must $n$ be for the margin of error to be at most 3 cm, still at 95% confidence with $\sigma = 25$ cm?

## Solving for n

Start from the requirement $\text{MOE} \le 3$. Smaller is fine too, so it is an inequality, not an equation:

$$z_{1-\alpha/2}\,\frac{\sigma}{\sqrt{n}} \le 3
\qquad\Longrightarrow\qquad
n \ge \left(\frac{z_{1-\alpha/2}\,\sigma}{3}\right)^2$$

Plug in the numbers:

$$n \ge \left(\frac{1.96 \times 25}{3}\right)^2 = (16.33)^2 \approx 266.78$$

Sample sizes are whole people, and rounding down would break the requirement, so round **up**: $n = 267$ adults. Check: at $n = 267$ the margin of error is $1.96 \times 25/\sqrt{267} \approx 2.999$ cm, just under 3.

## The general formula

For a target margin of error MOE:

$$n \ge \left(\frac{z_{1-\alpha/2}\,\sigma}{\text{MOE}}\right)^2$$

The chart below shows required $n$ against target MOE for these numbers. Because MOE sits in the denominator squared, precision is expensive: halving the margin of error quadruples the sample size. Going from 7 cm ($n = 49$) to 3.5 cm would already need about $n = 196$.

![](../Charts/chart-sample-size.png)

One practical catch: the formula needs $\sigma$, which is usually unknown before collecting data. In practice people plug in a pilot estimate or a rough guess from similar studies, then treat the resulting $n$ as approximate.

Next video: why "95% confident" is not "95% probability".
