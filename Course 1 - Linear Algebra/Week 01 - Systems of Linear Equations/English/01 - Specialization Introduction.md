# 01 - Specialization Introduction

Andrew Ng introduces the specialization and the instructor, Luis Serrano (PhD in pure math, ex-Google on the YouTube recommender, ex-Apple lead AI educator, Serrano Academy on YouTube, author of *Grokking Machine Learning*).

Why bother with the math at all? Vectors, matrices, gradients, optimization, probability distributions and p-values show up everywhere in ML. Knowing them means:

- understanding how and why the algorithms work, not just running them out of the box
- being able to customize models and judge which technique fits a problem
- debugging better — a model almost never works the first time, and the math tells you how to fix it
- maybe one day inventing a new algorithm yourself

The specialization has three courses:

1. **Linear algebra** (4 weeks) — vectors, matrices, linear transformations, systems of equations, determinants. A matrix is not just a grid of numbers, the same way a book is not just an array of letters. A neural network is basically matrices with activations in between, warping space layer by layer until the answer comes out.
2. **Calculus** — mainly maximizing and minimizing functions. Most learning algorithms define a cost function and minimize it (gradient descent, Adam, ...), so picturing what the derivative is doing helps you tune the optimizer.
3. **Probability and statistics** — models often output probabilities, and training can mean maximum likelihood estimation: find the model that most likely generated the data you have.

There are Python labs throughout, so basic Python is assumed, with resources to catch up. The level starts around high-school math and builds up to the core math used in ML and data science.

> Small corrections to the transcript: "priority distributions" is probability distributions, and the optimizer mentioned is Adam (not "atom").
