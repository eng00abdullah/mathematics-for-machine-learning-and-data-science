# 01 - Course Introduction

Second course of the specialization: calculus. The whole point, as Luis Serrano puts it, is that machine learning is mostly minimizing and maximizing functions, and derivatives are the tool for that.

The pattern to remember: build a cost (loss) function that says how bad the model is, then minimize it. Training a model = calculate the error, then use derivatives and gradients to make it smaller.

A few things this course adds on top of plain one-variable calculus:

- **Gradient descent** is just taking small steps downhill; the gradient tells you which direction is downhill. The few lines of code that implement it hide a derivative somebody derived first — understanding the calculus removes the black box.
- **High dimensions**: in ML the derivative is taken in spaces with 10,000 or a million dimensions. You cannot draw that, but the derivative is still captured by long vectors (gradient) and long matrices (second derivative / curvature).
- **Newton's method**: a faster minimizer that uses the second derivative. Gradient descent might need hundreds of steps where Newton needs a few — but it does not work for every application, mainly problems without too many parameters. The goal is a toolkit, not one magic method.
- Like course 1, there are code labs (notebooks) where the concepts run in real time, and snippets worth reusing in your own projects.
