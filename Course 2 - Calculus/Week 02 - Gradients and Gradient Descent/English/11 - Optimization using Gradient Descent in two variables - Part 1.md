# 11 - Optimization using Gradient Descent in two variables - Part 1

Now gradient descent with more than one variable, built up from the sauna example again. Earlier in the week you solved the sauna analytically: partial derivatives set to zero, candidates checked one by one. This time the goal is an iterative method, like the one-variable version.

## The okay method in two dimensions

Start somewhere in the sauna. Take trial steps in several directions (the lecture uses four), see which one lands in the coldest place, and move there. Repeat: probe again, move to the coldest neighbour, and keep going until you reach the coldest place or somewhere close to it.

The weak point is the same as in one variable: how do you pick the directions to probe? Random steps work, but there is a smarter choice.

Just like in one variable, the smart choice comes from derivatives. In two variables that means the gradient, which is the next video.
