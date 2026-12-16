# Matrix inverse

The inverse of a number is what you multiply it by to get $1$: the inverse of $2$ is $1/2$, the inverse of $-5$ is $-1/5$. The inverse of a matrix $A$, written $A^{-1}$, is the matrix that multiplies with $A$ to give the identity:

$$A A^{-1} = A^{-1} A = I$$

As a transformation, $A^{-1}$ undoes $A$: if $A$ turns the unit square into a parallelogram, $A^{-1}$ turns that parallelogram back into the square.

## Example

For our usual matrix:

$$A = \begin{bmatrix} 3 & 1 \\ 1 & 2 \end{bmatrix}, \qquad A^{-1} = \begin{bmatrix} 2/5 & -1/5 \\ -1/5 & 3/5 \end{bmatrix} = \frac{1}{5}\begin{bmatrix} 2 & -1 \\ -1 & 3 \end{bmatrix}$$

You can verify $A A^{-1} = I$ by multiplying it out.

The three panels show the square, the parallelogram after $A$, and the square again after applying $A^{-1}$.

![](../Charts/chart-inverse.png)

## How to find it

Write the unknown inverse as $\begin{bmatrix} a & b \\ c & d \end{bmatrix}$ and set $A A^{-1} = I$. That gives four dot products, i.e. a system of four linear equations in $a, b, c, d$. Solve by elimination and you get $a = 2/5$, $b = -1/5$, $c = -1/5$, $d = 3/5$. In practice you would let numpy do it, but it is good to know it is just solving linear equations, nothing new.

## Sometimes there is no inverse

The lecture does two quizzes. In the first, the inverse exists and comes out as $a = 1/4$, $b = -1/4$, $c = -1/8$, $d = 5/8$ (the matrix itself is only shown on screen). In the second, the system is

$$a + c = 1, \qquad 2b + 2d = 0, \qquad 2a + 2c = 0, \qquad b + d = 1$$

which is a contradiction: if $a + c = 1$ then $2a + 2c$ must be $2$, not $0$. So that matrix has no inverse. Next video explains exactly which matrices do and do not have one.

```python
import numpy as np
A = np.array([[3.0, 1.0], [1.0, 2.0]])
Ainv = np.linalg.inv(A)
print(Ainv)            # [[ 0.4 -0.2] [-0.2  0.6]]
print(A @ Ainv)        # [[1. 0.] [0. 1.]]
```
