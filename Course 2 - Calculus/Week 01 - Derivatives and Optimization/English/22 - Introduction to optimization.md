# 22 - Introduction to optimization

What are derivatives *for* in ML? **Optimization**: finding the maximum or minimum of a function. Training = define an error function, then minimize it to get the best model.

## The sauna

You are on a bench in a sauna, thermometer reads 85°C, and you want the coldest spot. Move left: 90°C, worse. Move right: 80°C, better — keep going that way, recording lower and lower temperatures, until moving either way makes it hotter. That must be the coldest spot.

Now look at tangent slopes along the temperature curve:

- Where moving right gets colder, slope $< 0$.
- Where moving left gets colder, slope $> 0$.
- At the coldest point, slope $= 0$.

So maxima and minima have derivative zero (lecture 06 again). But the converse is false: in a more complicated sauna there can be several zero-slope points, and only one is the actual coldest. The zero-slope points are **candidates** — called **local minima** (local maxima for the upside-down version) — and the best of them is the **global minimum**. The good news: instead of checking everywhere, you only check the candidates.

The chart below shows a temperature curve with several local minima and one global minimum.

![](../Charts/chart-optimization-minima.png)

Rule to keep: for a function differentiable everywhere, candidates for max/min are exactly the points where $f'(x) = 0$. (Points where the derivative does not exist, lecture 17, need separate checking in general.)
