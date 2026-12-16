# Covariance Matrix

The covariance matrix stores the variance of every feature and the covariance of every pair of features in one square matrix. For two features:

$$C = \begin{pmatrix} \text{var}(x) & \text{cov}(x,y) \\ \text{cov}(y,x) & \text{var}(y) \end{pmatrix}$$

Variances sit on the diagonal, covariances off the diagonal. Since $\text{cov}(x,y) = \text{cov}(y,x)$, the matrix is symmetric. Also $\text{cov}(x,x) = \text{var}(x)$, so really every entry is just "covariance of the row feature with the column feature".

This chart shows three datasets with the same variances (3 and 1 on the diagonal) but different covariances, and how the shape of the data changes.

![](../Charts/chart-covariance-trends.png)

> Note: the lecture's illustrative numbers are $\text{var}(x) = 3$, $\text{var}(y) = 1$, covariance $-2$, $0$, or $+2$. The $\pm 2$ cases cannot be exact: covariance is bounded by $|\text{cov}(x,y)| \le \sqrt{\text{var}(x)\,\text{var}(y)} = \sqrt{3} \approx 1.73$. The chart above uses $\pm 1.5$ instead, which is achievable. The lecture does say the numbers are approximate, but it is worth knowing the bound.

## Matrix formula

With data matrix $A$ (one observation per row, one feature per column) and $\mu$ the matrix of column means repeated on every row, the whole covariance matrix is one multiplication:

$$C = \frac{1}{n-1} (A - \mu)^T (A - \mu)$$

If $A$ is $n \times 2$, then $(A-\mu)^T$ is $2 \times n$ and the product is $2 \times 2$, as it should be. Expanding the entries gives exactly $\text{var}(x)$, $\text{cov}(x,y)$, $\text{cov}(y,x)$, $\text{var}(y)$. The same formula works for any number of features: $n$ observations of 5 features give a $5 \times 5$ covariance matrix.

Lecture example: 8 observations with column means $\mu_x = 8$ and $\mu_y = 6$, so the factor in front is $\frac{1}{7}$. The result has similar $x$ and $y$ variances on the diagonal and a negative covariance, matching the downward trend in the data. (The individual data values are only shown on screen, not in the transcript, so `week04_code.py` demonstrates the formula on its own dataset and checks it against `np.cov`.)

> Note: watch the parentheses. It is $\frac{1}{n-1}(A-\mu)^T(A-\mu)$, not $\frac{1}{n} - 1$ times something. In code, centre first, then `Xc.T @ Xc / (n - 1)`.
