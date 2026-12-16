# Bases in Linear Algebra

A basis is a set of vectors that defines a space: by walking along those directions (any amount, including fractions and backwards) you can reach every point in the space. In other words, every point can be written as a linear combination of the basis vectors.

The standard basis $(1,0)$ and $(0,1)$ is just one choice. Almost any two vectors in the plane form a basis, for example $(2,1)$ and $(-1,2)$: pick any target point and you can get there by combining those two directions.

The exception is when the two vectors lie on the same line, pointing the same way or exactly opposite. Then you only really have one direction, you can only cover that line, and the rest of the plane is unreachable. That pair is not a basis of the plane.

This chart shows two pairs that are bases of the plane and one pair that is not.

![](../Charts/chart-basis-directions.png)

The formal definition comes in the next video (span + linear independence), but the walking picture is the one to keep in your head: a basis gives you exactly the directions you need to reach everything, with nothing wasted.
