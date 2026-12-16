# 03 - Machine Learning Motivation

Week 1 plan: the intuition of the derivative (starting with velocity), derivatives of the basic functions (constant, linear, quadratic, exponential, logarithmic), then the rules for combining them (scalar multiplication, sum, product, chain). The payoff is optimization — finding maxima and minima — because training a model means minimizing a loss function. Two loss functions get introduced this week: squared loss and log loss.

## Example 1: house prices (regression)

Predict house price from number of bedrooms. The data table has houses with 1, 2, 3, 5, 6, 7, 8 and 10 bedrooms and their prices; the 9-bedroom house is missing its price, and that is what we predict. (The full price table is only shown on screen — the transcript reads out just the 1-bedroom house at \$150,000 and cuts off on the second price, so I am not inventing the rest.)

Plot bedrooms (horizontal) against price (vertical): the data are dots. Here the model is simply a line that goes as close as possible to all the points. Model training starts from a random line and keeps tweaking it to improve the fit on the existing points. After training, the line predicts **\$950,000** for the 9-bedroom house. This is a **linear regression** problem.

## Example 2: alien language (classification)

Aliens say sentences made of "aack" and "beep", and each alien is happy or sad:

| Sentence | aack count | beep count | Mood |
|---|---|---|---|
| aack aack aack | 3 | 0 | happy |
| beep beep | 0 | 2 | sad |
| aack beep aack | 2 | 1 | happy |
| aack beep beep beep | 1 | 3 | sad |

Plot aack count (horizontal) against beep count (vertical). Again the model is a line, but now its job is to split the happy points from the sad points, dividing the plane into a happy region and a sad region. A new sentence is classified by which side of the line it lands on. It may make mistakes, but mostly it should do well. Classifying happy vs sad = **sentiment analysis**, a classification problem.

## The point

Both examples look simple, but training hides a lot of math: gradients, derivatives, optimization, loss and cost functions, gradient descent. That machinery is what this course unpacks, and it applies far beyond these two examples — neural networks included.
