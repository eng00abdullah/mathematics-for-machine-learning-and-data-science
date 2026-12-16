# 14 - Visualizing data: Kernel density estimation

A histogram is technically a density (non-negative, area 1), but it is a jagged one: the bar edges and jumps come from the binning choice, not from the data. **Kernel density estimation (KDE)** produces a smooth estimate of the PDF instead.

The idea: put a small Gaussian "mountain" (the **kernel**) on top of every data point, then average all the mountains:

$$\hat{f}(x) = \frac{1}{n}\sum_{i=1}^{n} \frac{1}{h}\,\phi\left(\frac{x - x_i}{h}\right)$$

where $\phi$ is the standard normal density and $h$ is the **bandwidth**, the $\sigma$ of each little Gaussian. Since each kernel has area 1, the average also has area 1, as a density must. Where points are dense the mountains pile up and $\hat{f}$ is high; where there are no points it falls toward 0.

The bandwidth is the one real choice, and it matters:

- Too small: every point gets its own spike, the estimate is noisy.
- Too large: everything is smeared together and real structure (like two separate groups) disappears.

The chart below uses a synthetic sample of 300 points from two groups, so you can see the small-bandwidth spikes, a reasonable curve that keeps both bumps, and the oversmoothed curve that merges them. (Synthetic data, generated in `make_charts.py` — the lecture's advertising data is not reproduced here.)

![](../Charts/chart-kde-bandwidth.png)

With only the 12 newspaper samples the KDE looks rough, as the lecture shows; with the full dataset it becomes a smooth curve resembling the underlying PDF. KDE is an estimate, not the truth: it can put density where no data can actually occur (for example below 0 for budgets), and its quality depends on the bandwidth rule. `week02_code.py` checks that a SciPy KDE integrates to about 1 (0.9998 on a grid), as it should.
