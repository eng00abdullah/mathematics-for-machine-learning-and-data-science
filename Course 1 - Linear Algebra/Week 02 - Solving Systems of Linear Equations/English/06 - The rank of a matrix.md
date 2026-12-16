# The rank of a matrix

Rank measures how much information a matrix (or its system of equations) actually carries — how many equations bring something new.

## Why it matters: image compression

An image is a matrix of pixel intensities. The example image in the video has rank 200, which is high and expensive to store. Singular value decomposition (SVD, a later topic) can approximate it by a lower-rank matrix that takes much less space: the rank 15 and rank 50 versions look very close to the original, while rank 1, 2, 5 are visibly blurrier.

The chart below shows the same effect on a synthetic image (not the course photo), with the relative error printed under each rank.

![](../Charts/chart-rank-svd-approximation.png)

## Rank as pieces of information

Think of sentences about a dog and a cat. "The dog is black, the cat is orange" is two pieces of information: rank 2. "The dog is black, the dog is black" repeats itself: rank 1. "The dog, the cat" says nothing about colour: rank 0.

Same for equations:

- $5a + b = 17$, $4a - 3b = 6$: each equation narrows things down further, first to a line, then to a point. Two pieces of information, rank 2.
- $a + b = 10$, $2a + 2b = 20$: the second equation repeats the first. You only get down to a line. Rank 1.
- $0 = 0$, $0 = 0$: no information, every $(a, b)$ works. Rank 0.

The rank of a matrix is defined as the rank of its corresponding system, so those matrices have ranks 2, 1 and 0 respectively.

## Rank and the solution space

For the homogeneous system (constants set to zero), look at the dimension of the solution space:

- Rank 2: only $a = 0$, $b = 0$ — a point, dimension 0.
- Rank 1: solutions form a line, dimension 1.
- Rank 0: every $(a, b)$ works — the whole plane, dimension 2.

In each case $\text{rank} + \dim(\text{solution space}) = 2$, the number of variables.

> Small correction to the video wording: it says the rank plus the solution-space dimension adds up to the number of rows. That is true here only because the matrices are square. In general it adds up to the number of columns, i.e. the number of variables: $\text{rank} + \dim(\text{solution space}) = n$ for $n$ unknowns.

A matrix is non-singular if and only if it has full rank — rank equal to the number of rows (for a square matrix). Every equation brings new information, no redundancy.

## Quiz from the video

The two matrices from before: the non-singular one has solution-space dimension 0, so rank 2; the singular one has dimension 1, so rank 1. In code, `np.linalg.matrix_rank` gives the same: rank 2 for $\begin{bmatrix}5&1\\4&-3\end{bmatrix}$, rank 1 for $\begin{bmatrix}1&1\\2&2\end{bmatrix}$, rank 0 for the zero matrix.
