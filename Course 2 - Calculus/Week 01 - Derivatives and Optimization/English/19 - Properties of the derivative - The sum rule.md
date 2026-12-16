# 19 - Properties of the derivative - The sum rule

If $f = g + h$, then:

$$f'(x) = g'(x) + h'(x)$$

The boat story: a kid runs inside a moving boat, both in the same direction. Boat moves 10, kid moves 2 inside the boat, so relative to the earth the kid moved $10 + 2 = 12$. Distances add. Velocities too: boat at 0.6 m/s plus kid at 0.05 m/s gives $0.65$ m/s relative to the earth. If distances add, derivatives (velocities) add.

On a distance-vs-time plot there are three curves: kid-in-boat, boat, and their sum (kid relative to earth). Over a small interval $\Delta t$, the vertical steps satisfy $\Delta x_{total} = \Delta x_{boat} + \Delta x_{child}$. Divide everything by the same $\Delta t$ and average velocities add; let $\Delta t \to 0$ and derivatives add. The slope of the sum curve is the sum of the slopes.

Together with the scalar rule this already handles any polynomial term by term, e.g. $(3x^2 + 5x + 7)' = 6x + 5 + 0$. It also works for subtraction, since subtracting is adding a $-1$ multiple.
