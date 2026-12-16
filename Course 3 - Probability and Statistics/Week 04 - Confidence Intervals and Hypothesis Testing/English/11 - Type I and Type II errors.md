# 11 - Type I and Type II errors

Any decision based on partial information can be wrong, in exactly two ways. For the spam filter, with $H_0$ = "ham" and $H_1$ = "spam":

|  | Truth: $H_0$ (ham) | Truth: $H_1$ (spam) |
|---|---|---|
| Reject $H_0$ (spam box) | **Type I error** (false positive) | Correct |
| Do not reject $H_0$ (inbox) | Correct | **Type II error** (false negative) |

- **Type I error**: rejecting $H_0$ when it was actually true — a good email sent to the spam box.
- **Type II error**: failing to reject $H_0$ when it was actually false — a spam email landing in the inbox.

You never find out which cell you landed in, because you do not know the ground truth. All you can do is design the test so the error probabilities stay below levels you can tolerate.

## Significance level alpha

The two errors are not equally bad. Losing a good email forever is worse than seeing one spam, so Type I errors are the ones to control tightly. The maximum probability of a Type I error you are willing to tolerate is the **significance level** $\alpha$:

$$\alpha = P(\text{reject } H_0 \mid H_0 \text{ true})$$

Typical values: $\alpha = 0.05$ or $0.01$. The extremes show why it is a design choice: $\alpha = 0$ means never call anything spam (no Type I errors, but every spam gets through), $\alpha = 1$ means call everything spam (every ham email is a Type I error). Both are useless.

The catch: for a fixed sample size, pushing $\alpha$ down pushes the Type II error probability up. There is a trade-off, and $\alpha$ is where you set it. It also determines the decision threshold: how strong the evidence must be before you reject $H_0$.

The chart below shows both errors for the height test used in the next videos ($H_0$: $\mu = 66.7$, right-tailed, $\alpha = 0.05$, critical value 68.26), in the scenario where the true mean is actually 70. The red area is $\alpha = 0.05$; the orange area left of the critical value under the $\mu = 70$ curve is the Type II probability $\beta \approx 0.033$.

![](../Charts/chart-type-errors.png)

Next video: the three shapes a test can take — right-tailed, left-tailed, two-tailed.
