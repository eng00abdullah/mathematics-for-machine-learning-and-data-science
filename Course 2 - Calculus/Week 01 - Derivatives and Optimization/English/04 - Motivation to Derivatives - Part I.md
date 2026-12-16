# 04 - Motivation to Derivatives - Part I

My favorite picture of a derivative is velocity. Drive 100 km in one hour and your *average* velocity is 100 km/h — but you may have started fast, slowed down, stopped, sped up, even reversed. The question "how fast am I going right now?" is the **instantaneous velocity**, and that is exactly what a derivative is: the instantaneous rate of change of a function. Here the function is distance, its derivative is velocity.

## The broken speedometer

The speedometer breaks, but an app records the distance traveled every 5 seconds for a minute. Quiz 1: is the car moving at constant speed? No — between 10 and 15 s it covered 80 m, but between 15 and 20 s only 63 m. Same 5-second interval, different distances, so the speed is not constant. (The full table is on screen only; the values read out are the ones used below.)

Quiz 2: can you get the exact velocity at $t = 12.5$ s from that table? No. You only know averages over intervals; inside the 10–15 s interval the car could have been faster or slower than average at 12.5 s.

Quiz 3: average velocity from 10 to 15 s? Distance went from 122 m to 202 m:

$$\frac{\Delta x}{\Delta t} = \frac{202 - 122}{15 - 10} = \frac{80}{5} = 16 \text{ m/s}$$

On the graph (time horizontal, distance vertical) this is the slope of the line joining $(10, 122)$ and $(15, 202)$ — rise over run, where rise = change in distance, run = change in time. Average velocity and secant slope are the same number.

The chart below shows that secant on the left, and on the right how shrinking the interval turns secants into the tangent (next video).

![](../Charts/chart-average-velocity-secant.png)

## Better estimates from finer data

16 m/s is a decent estimate for the velocity at 12.5 s, but with measurements every second we can do better: use the interval 12–13 s, where distance went from 155 m to 170 m:

$$\frac{170 - 155}{13 - 12} = \frac{15}{1} = 15 \text{ m/s}$$

Still not exact, but a much better estimate. The pattern is the whole idea: finer and finer intervals give better and better estimates, and the limit of that process is the derivative.
