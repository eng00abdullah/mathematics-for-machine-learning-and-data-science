# 24 - Probability Density Function

The curve is the **probability density function (PDF)**, written $f_X(x)$ (lowercase $f$, subscript = the variable). It is the continuous counterpart of the PMF $p(x)$, but with a crucial difference: $f_X(x)$ itself is *not* a probability. Probability is area:

$$P(a \le X \le b) = \text{area under } f_X \text{ between } a \text{ and } b = \int_a^b f_X(x)\,dx$$

Uniform call wait, 0 to 5 minutes, all windows equally likely: the PDF is a rectangle of height $1/5 = 0.2$ (width 5, area 1). Then $P(2 \le T \le 3) = 1 \times 0.2 = 0.2$, and halving the window halves the probability: $P(2 \le T \le 2.5) = 0.5 \times 0.2 = 0.1$. Height stayed the same; area changed. And $P(T = 2 \text{ exactly})$ is the area of a line segment: 0.

Requirements for a PDF: defined on the whole real line (can be zero on parts of it), $f_X(x) \ge 0$ everywhere, and total area under the curve $= 1$. A PDF value can exceed 1 (a narrow tall rectangle) — only areas must be $\le 1$.

The right panel of the chart below shows the uniform case with the 2-3 minute area shaded.

![](../Charts/chart-continuous-pdf.png)

Summary of the pair: discrete -> PMF $p(x) = P(X = x)$, sum to 1. Continuous -> PDF $f_X(x)$, area to 1, $P(X = x) = 0$ for every single point.
