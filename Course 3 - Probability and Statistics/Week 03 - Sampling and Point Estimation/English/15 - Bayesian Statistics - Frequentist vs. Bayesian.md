# 15 - Bayesian Statistics - Frequentist vs. Bayesian

A frequentist and a Bayesian find a coin in the street, toss it 10 times, get 8 heads and 2 tails.

- **Frequentist**: "$p = 0.8$." The data says 8 out of 10, done. (This is exactly the MLE from lecture 10.)
- **Bayesian**: "Coins are almost always fair, so I believed $p \approx 0.5$ before tossing. The evidence pushes me a bit, but only a bit — maybe slightly above 0.5."

The difference is the **prior**: a belief about the parameter *before* seeing data, which then gets updated by the evidence.

## The two philosophies

| | Frequentist | Bayesian |
|---|---|---|
| Probability means | long-run frequency over infinite repetitions | degree of belief / certainty |
| Prior | no such concept; evidence only | central: start with a belief, update it |
| Goal | model with greatest likelihood of the data | updated belief about the model after data |
| Point estimate so far | MLE | MAP (next video) |

Neither is "the correct one" — they answer slightly different questions. The frequentist asks which parameter makes the data most probable. The Bayesian asks what to believe about the parameter now, given what was believed before and what was just seen.

Practical upshot: with little data, the prior matters a lot. With lots of data, the evidence overwhelms any reasonable prior and the two approaches agree. Lecture 18 shows both effects with actual numbers.
