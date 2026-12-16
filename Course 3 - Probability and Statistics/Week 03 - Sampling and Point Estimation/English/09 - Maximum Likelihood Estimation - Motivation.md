# 09 - Maximum Likelihood Estimation - Motivation

The idea behind MLE, in one sentence: you see some evidence, several scenarios could have produced it, and you pick the scenario under which the evidence was *most probable*.

## Popcorn on the floor

You walk into a living room and find popcorn scattered by the couch. What happened?

- People watching a movie — popcorn on the floor is **highly** probable.
- People playing board games — **medium**.
- Somebody taking a nap — **low**, naps do not produce popcorn.

So you infer: movie night. Formally, you compared

$$P(\text{popcorn} \mid \text{movie}) \;>\; P(\text{popcorn} \mid \text{board games}) \;>\; P(\text{popcorn} \mid \text{nap})$$

and picked the scenario maximizing $P(\text{evidence} \mid \text{scenario})$. That conditional probability, viewed as a function of the scenario, is the **likelihood**.

## The ML version

Same move with models instead of scenarios. You have data and several candidate models. Compute $P(\text{data} \mid \text{model})$ for each, pick the model that gives the data the highest probability:

$$\hat{\theta}_{\text{MLE}} = \arg\max_\theta \; P(\text{data} \mid \theta)$$

Linear regression fits here too: imagine each candidate line generates points scattered near itself, like houses built near a road. The best line is the one under which your actual points were most likely to appear. Lecture 12 shows this is exactly least squares.
