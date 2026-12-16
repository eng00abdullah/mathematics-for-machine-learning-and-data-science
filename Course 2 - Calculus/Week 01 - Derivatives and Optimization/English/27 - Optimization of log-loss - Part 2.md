# 27 - Optimization of log-loss - Part 2

Step back: the coin game *was* machine learning. Dataset = the 10 flips (7 heads, 3 tails); model = a coin with parameter $p$; training = find the $p$ that best fits the data, by minimizing log loss. Answer $p = 0.7$ — the observed frequency of heads, which makes sense.

## Why the logarithm? Two reasons

**1. Derivatives of sums are easy, derivatives of products are not.** The product rule for two factors is fine, but a likelihood over many data points is a product of many terms; iterating the product rule gets messy fast. Taking log first turns it into a sum, whose derivative is term-by-term simple — like the $\frac{6}{p} + \frac{2}{1-p} + \dots$ form shown on screen (the exact counts there are screen-only; the shape is the point: each observation contributes a simple fraction). Denominators are a small price for that simplicity, and they come from $(\log p)' = 1/p$.

**2. Tiny products underflow.** A probability that is a product of 1000 numbers in $(0,1)$ can be absurdly small — e.g. $0.5^{1000} \approx 9.3 \times 10^{-302}$, near the limit of what a computer can represent, and longer products just become 0. But the log of that is $1000\log 0.5 \approx -693.1$, a perfectly comfortable number. Logs turn "impossibly small" into "large negative", which computers handle fine.

Rule of thumb from the lecture: whenever ML hands you a complicated product (especially of probabilities), think logarithm — it simplifies the math and the numerics at the same time.
