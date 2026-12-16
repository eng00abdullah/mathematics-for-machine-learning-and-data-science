# 14 - Back to Bayesics

MLE has a blind spot, and the popcorn example exposes it. Add a fourth scenario: a **popcorn-throwing contest**. If there was a contest, popcorn on the floor is almost guaranteed — $P(\text{popcorn} \mid \text{contest})$ is even higher than $P(\text{popcorn} \mid \text{movie})$. Pure MLE would pick the contest.

But that is clearly wrong. Movie nights happen all the time; popcorn-throwing contests basically never happen. The scenario itself has a probability, and it should count:

$$P(\text{popcorn} \mid \text{scenario}) \times P(\text{scenario})$$

$P(\text{movie})$ is much larger than $P(\text{contest})$, large enough to flip the inequality back to movies. And notice the product is familiar:

$$P(A \mid B)\,P(B) = P(A \cap B)$$

So what we are really maximizing is the probability that the evidence **and** the scenario happened together — which is what we actually care about. MLE only maximized the first factor. The second factor, $P(\text{scenario})$, is the **prior**, and bringing it in is the whole Bayesian move of the next lectures.
