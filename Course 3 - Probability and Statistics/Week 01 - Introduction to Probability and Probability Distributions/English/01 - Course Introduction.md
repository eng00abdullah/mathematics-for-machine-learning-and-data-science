# 01 - Course Introduction

Third and final course of the specialization: probability and statistics. Andrew Ng and Luis Serrano explain why it matters for ML before any formulas.

Main points:

- Many ML outputs are really probabilities. A spam classifier does not just say "spam" — it estimates $P(\text{spam} \mid \text{words})$. Knowing that framing helps you decide what to do with the output (spam folder or inbox?) and how to fix a model that is not working.
- **Bayes theorem** is the tool for "probability of A given B". Their teaser example: a positive test for a rare illness still probably means you do not have it. That is worked out properly in lectures 12-13.
- **Maximum likelihood estimation** is how many models are trained: pick the model that most likely produced your data. Squared error in linear regression is not arbitrary — it comes from assuming the noise is Gaussian. L2 regularization similarly comes from a Gaussian assumption on the coefficients.
- **Hypothesis testing**: is this drug actually helping? Did this webpage change really increase views? The course defines confidence, confidence interval and p-value precisely, because the popular versions of those words are often wrong.

So the course is less about memorizing distributions and more about a way of thinking: design algorithms, interpret outputs, and know why a cost function looks the way it does.
