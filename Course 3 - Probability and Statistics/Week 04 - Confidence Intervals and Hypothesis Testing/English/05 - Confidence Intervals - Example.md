# 05 - Confidence Intervals - Example

Statistopia has 6,000 adults. You sample 49 of them at random and get a mean height of $\bar{x} = 170$ cm. The population standard deviation is known: $\sigma = 25$ cm. Find a 95% confidence interval for the true mean height $\mu$.

## The calculation

Critical value for 95%: $z_{0.975} = 1.96$. Standard error:

$$\frac{\sigma}{\sqrt{n}} = \frac{25}{\sqrt{49}} = \frac{25}{7} \approx 3.57 \text{ cm}$$

Margin of error:

$$\text{MOE} = 1.96 \times \frac{25}{7} = 7.0 \text{ cm}$$

(the numbers were chosen to come out clean). So the interval is

$$170 \pm 7 \quad\Longrightarrow\quad (163,\ 177) \text{ cm}$$

We are 95% confident the average adult height in Statistopia lies between 163 and 177 cm — meaning intervals built this way contain the true mean 95% of the time (video 07 is about why the wording matters).

> Correction: the lecture says the margin of error formula is "1 minus z of alpha over 2, times sigma over root n". Read literally that would be $(1 - z_{\alpha/2})\,\sigma/\sqrt{n}$, which is wrong. The critical value is $z_{1-\alpha/2}$ — the "1 minus" belongs inside the subscript, as the lecture's own arithmetic ($1.96 \times 25/7$) confirms.

Note the 6,000 never enters the calculation. As long as the sample is a small fraction of the population, the population size does not affect the interval; only $n$, $\sigma$ and the confidence level do.

Next video: 7 cm feels wide — how big a sample would make it 3 cm?
