# 10 - Gradient Descent and Backpropagation

Now scale up: a network with three layers of weights. Inputs $x_1, x_2$, a first hidden layer, a second hidden layer, and the output $\hat{y}$. The loss is still log loss; we still need $\partial L / \partial(\text{every weight and bias})$.

## Layer superscripts

With this many parameters, notation has to carry the layer. Everything in layer 1 gets superscript $(1)$: weights $w^{(1)}$, biases $b^{(1)}$, sums $z^{(1)}$, activations $a^{(1)}$. Layer 2 gets $(2)$, the output layer $(3)$, and if you keep adding layers the superscripts keep counting: $(4), (5), (6), \dots$

## Backpropagation = chain rule with reuse

**Backpropagation** is the method for training these networks, and it is nothing exotic: calculate a lot of derivatives with the chain rule, then do the gradient descent step. The only new difficulty is bookkeeping — longer chains, more variables.

Work from the end backwards:

- Output layer: $\partial L / \partial w^{(3)}$ is a product of three factors (through $\hat{y}$ and $z^{(3)}$), exactly like the output layer in the last video. Same for the bias.
- Second layer: $\partial L / \partial w^{(2)}$ needs a longer chain — every variable between $w^{(2)}$ and $L$ contributes a factor. But each factor is still either a linear derivative (a weight or an activation) or a sigmoid derivative $a(1-a)$. Easy pieces, many of them.
- First layer: longer still.

The key efficiency: the chains share their tails. The part of the chain from the second layer to $L$ was already computed when doing the output layer, so store those derivatives and reuse them instead of recomputing. Keep a repository of already-computed derivatives and build each new one from stored pieces times a few new factors. That reuse is what makes backpropagation fast — it is the same idea as dynamic programming.

> Note on the transcript: it says $\partial L / \partial w^{(2)}$ twice where the second one should be the first layer, $w^{(1)}$ — the exact subscripts are on screen only. The point stands either way: each layer's chain extends the previous one.

## You will not do this by hand

In practice, packages (autograd in PyTorch, TensorFlow, JAX) compute all of this for you. The lecture's philosophy, and a good one: see it done carefully once, understand that it is only the chain rule plus reuse, then use the packages and go fast.

That finishes the neural network half of the week. The rest is a different optimizer: Newton's method.
