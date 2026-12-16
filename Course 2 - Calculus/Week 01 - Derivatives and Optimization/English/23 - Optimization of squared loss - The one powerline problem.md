# 23 - Optimization of squared loss - The one powerline problem

Setup for the next three videos: you must build a house and connect it to several power lines. Connecting is expensive — the cable cost grows with distance. If the distance to a power line is $x$ meters, the connection cost is $x^2$ (distance squared). Goal: place the house to minimize total cost.

This cost function is not an artificial puzzle: it is essentially the **squared error / squared loss**, one of the most important functions in ML, used to train linear regression and some neural networks.

## One power line

Trivial: build right next to it. Distance $0$, cost $0^2 = 0$, and cost can never go below 0. Done.

The interesting cases start with two power lines, where you cannot be next to both at once.
