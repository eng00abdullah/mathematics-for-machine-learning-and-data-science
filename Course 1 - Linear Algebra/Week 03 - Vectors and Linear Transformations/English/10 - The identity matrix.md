# The identity matrix

The number $1$ is special because multiplying by it changes nothing. The identity matrix $I$ plays the same role for matrices.

## What it looks like

Ones on the diagonal, zeros everywhere else. In 2D:

$$I = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$$

and the same pattern for any size, for example $5 \times 5$.

## Why it works

Multiply $I$ by any vector, say $(a, b, c, d, e)$. The first entry of the result is the dot product of the first row of $I$ with the vector, which is just $a$. Same for every entry, so you get the vector back unchanged:

$$I x = x \qquad \text{and} \qquad IA = AI = A$$

As a linear transformation it is the simplest one there is: every point goes to itself, $(0,0) \to (0,0)$, $(1,0) \to (1,0)$, $(0,1) \to (0,1)$, and the grid does not move at all.

The picture is deliberately boring — before and after look identical, which is the point.

![](../Charts/chart-identity.png)

Keep $I$ in mind for the next video: the inverse of a matrix is defined as the matrix that multiplies with it to give $I$, the same way $1/2$ multiplies with $2$ to give $1$.

```python
import numpy as np
I = np.eye(5)
I @ np.array([1, 2, 3, 4, 5], dtype=float)  # [1. 2. 3. 4. 5.]
```
