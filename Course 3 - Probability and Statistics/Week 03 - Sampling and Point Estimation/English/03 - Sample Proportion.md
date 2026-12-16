# 03 - Sample Proportion

Same idea as the sample mean, but for a yes/no characteristic: what fraction of the population has it?

$$P = \frac{\text{number in population with the characteristic}}{N} \qquad \hat{p} = \frac{\text{number in sample with the characteristic}}{n}$$

$P$ is the **population proportion**, $\hat{p}$ (p-hat) is the **sample proportion** that estimates it. The hat means "estimate" — you will see hats everywhere from now on.

## Bicycles in Statistopia

10 people, everyone owns either a car or a bicycle. 4 own a bicycle:

$$P = \frac{4}{10} = 0.40 = 40\%$$

Now take a random sample of 6 people, of whom 2 own a bicycle:

$$\hat{p} = \frac{2}{6} \approx 0.333 = 33.3\%$$

$\hat{p} = 33.3\%$ is our estimate of the true $P = 40\%$. Not exact — with only 6 people it cannot be — but it is in the right area, and a bigger random sample would land closer.

## A proportion is secretly a mean

Code bicycle = 1, car = 0. Then the proportion is just the average of those 0/1 values: $(1+1+0+0+0+0)/6 = 2/6$. So everything we learn about sample means (law of large numbers, CLT) applies to proportions too. This is also why the Bernoulli MLE later in the week turns out to be $\hat{p} = k/n$.
