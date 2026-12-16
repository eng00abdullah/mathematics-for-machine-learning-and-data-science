# 10 - Defining Hypotheses

**Hypothesis testing** is a procedure for deciding, from data, whether a belief about a population is likely true or false. The running example is a spam filter.

## Null and alternative

Every test has two competing statements:

- **Null hypothesis** $H_0$: the baseline assumption — nothing special is happening. For the spam filter: the email is ham (not spam). This is the safe default, because deleting a good email is worse than letting one spam through.
- **Alternative hypothesis** $H_1$: the competing claim, usually the one you are trying to establish. Here: the email is spam.

The two must be **mutually exclusive** — an email cannot be both ham and spam — and together they should cover the possibilities. Hypotheses are statements about population parameters, never about the sample: "$\mu = 66.7$" is a hypothesis, "$\bar{x} = 68.442$" is just data.

## The asymmetry

This is the part people get wrong. The test can only really speak in one direction:

- Strong evidence against $H_0$ (trigger phrases like "earn extra cash", "risk free", "act immediately" — phrases very unlikely in a genuine email): **reject $H_0$**, treat the email as spam.
- Weak evidence: **fail to reject $H_0$**. That does *not* prove the email is ham. It only means there was not enough evidence to call it spam.

> Correction: the lecture at one point says, for the weak-evidence case, "then you can reject the null hypothesis" — that is backwards; it should be "then you *cannot* reject the null hypothesis". The rest of the video states the asymmetry correctly. It also says the trigger phrases "are very likely to happen if the email is not spam" — again backwards: they are very *unlikely* in ham, which is exactly why they are evidence for spam.

So the design rule: put the claim you want to establish in $H_1$, and the safe default in $H_0$, because the test is built to detect evidence against $H_0$.

Next video: the two ways the decision can go wrong.
