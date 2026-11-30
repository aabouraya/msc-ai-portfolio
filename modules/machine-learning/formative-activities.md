---
title: Formative Activities
short_title: Formative activities
module: machine-learning
nav_order: 3
permalink: /modules/machine-learning/formative-activities/
summary: >-
  My experiments, and what each taught me.
---

{% assign img = '/assets/img/machine-learning/formative/' %}
{% assign nb = 'https://github.com/aabouraya/msc-ai-portfolio/blob/master/artefacts/machine-learning/unit03/' %}

## 1. Correlation and regression (Unit 3)

> Run all four of these programmes and change variables as needed to observe
> how the change in data points impacts correlation and regression.

I ran the four notebooks. In each one I changed one thing, either in the data
or in the model, and compared the results before and after. The notebooks with
their outputs are linked under each heading.

### Covariance and Pearson correlation · [notebook]({{ nb }}ex1_covariance_pearson_correlation.ipynb)

<figure>
  <a href="{{ img | append: 'correlation-noise-flip.png' | relative_url }}"><img src="{{ img | append: 'correlation-noise-flip.png' | relative_url }}" alt="Three scatter plots of 1,000 points. Original, with noise times 10: a tight upward band, covariance 389.8, r 0.888. More noise, times 40: a wide, loose cloud, covariance 403.0, r 0.446. Flipped, minus data1: a tight downward band, covariance minus 380.9, r minus 0.883." loading="lazy"></a>
  <figcaption>The same data with more noise, then with the relationship reversed.</figcaption>
</figure>

When I quadrupled the noise, r halved, from 0.888 to 0.446, but the covariance
hardly changed (390 to 403). When I reversed `data1`, both values turned
negative (r = −0.883), while the strength of the relationship stayed the same.
Covariance shows the direction of a relationship but not how strong it is,
because its size depends on the units of the data. Only r, which is scaled to
lie between −1 and 1, can be compared across datasets.

### Linear regression · [notebook]({{ nb }}ex2_linear_regression.ipynb)

<figure>
  <a href="{{ img | append: 'regression-outlier.png' | relative_url }}"><img src="{{ img | append: 'regression-outlier.png' | relative_url }}" alt="Scatter plot of car age against speed. The line fitted to the original 13 cars slopes downward. Adding one red outlier at age 17 and speed 150 makes the refitted dashed line slope upward." loading="lazy"></a>
  <figcaption>One added point reverses the slope of the line.</figcaption>
</figure>

| | Slope | r | Prediction at x = 10 |
| --- | --- | --- | --- |
| Original 13 cars | −1.75 | −0.76 | 85.6 |
| Plus one outlier (17, 150) | +0.55 | +0.14 | 95.0 |

Adding one point out of 14 turned a fairly strong negative relationship into a
weak positive one. Least squares squares each error, so one point far from the
others has a disproportionate pull on the line. On a dataset this small, one
bad record can reverse the conclusion.

### Multiple linear regression · [notebook]({{ nb }}ex3_multiple_linear_regression.ipynb)

The model was trained on cars weighing 790 to 1,746 kg, with engines of 900 to
2,500 cm³.

| Weight, volume | Predicted CO₂ | Inside the training range? |
| --- | --- | --- |
| 1,200 kg, 1,600 cm³ | 101.2 g | Yes |
| 1,700 kg, 2,000 cm³ | 108.1 g | Yes |
| 3,300 kg, 1,300 cm³ | 114.8 g | No, nearly twice the heaviest car |
| 20,000 kg, 1,300 cm³ | 240.9 g | No, a truck |
| 0 kg, 0 cm³ | 79.7 g | No, a car that does not exist |

The tutorial's own example, a 2,300 kg car, is already outside the range of the
data. The 3,300 kg prediction looks plausible, but nothing in the data can
confirm it; the model just assumes the straight line continues. A car with no
mass and no engine still emits 79.7 g, which is simply the intercept. The model
never warns that it is extrapolating.

### Polynomial regression · [notebook]({{ nb }}ex4_polynomial_regression.ipynb)

<figure>
  <a href="{{ img | append: 'polynomial-degrees.png' | relative_url }}"><img src="{{ img | append: 'polynomial-degrees.png' | relative_url }}" alt="Three fits to the same 18 points, speed against hour of day, which dip and then rise. Degree 1 is a straight line that misses the dip, R squared 0.182. Degree 3 is a smooth curve following the dip, R squared 0.943. Degree 10 is a wiggly curve through almost every point, with an extra bump near hour 20, R squared 0.992." loading="lazy"></a>
  <figcaption>Underfitting, a good fit, and overfitting.</figcaption>
</figure>

| Degree | R² | Prediction at x = 30 |
| --- | --- | --- |
| 1 | 0.182 | 96.9 |
| 3 | 0.943 | 38.0 |
| 10 | 0.992 | 88,806.1 |

The degree 10 model has the best R², yet its prediction is absurd: a car doing
88,806. R² measured on the training data rewards a model for memorising the
points, not for capturing the pattern. Choosing the degree needs data the model
has not seen, for example through cross-validation. There is also a deeper
problem: x is an hour of the day, so x = 30 does not exist. Even the
reasonable-looking 38.0 answers a question the data cannot ask.

**Reflection.** All four notebooks ran without errors and printed a confident
number every time. Each problem I found came from the data, not the code: noise,
one outlier, a prediction outside the data's range, a model too flexible for 18
points. A summary statistic such as r, a slope or R² describes only the data it
was calculated on, and none of the models warned me when that data could not
support the question being asked. That is why a dataset's size, range and
quality decide what a model can legitimately claim (LO2).

These failures also matter professionally (LO1). Suppose I reported R² = 0.99,
or a CO₂ figure for a 3,300 kg car, without stating its limits. A decision about
emissions or road safety could then rest on a number that only looks rigorous.
From now on I will plot the data before fitting anything, state the training
range alongside each prediction, and judge a model on held-out data rather than
on how well it fits the points it learned from.

## 2. Jaccard distance

> Calculate the Jaccard distance for (Jack, Mary), (Jack, Jim) and (Jim, Mary).

| Name | Gender | Fever | Cough | Test-1 | Test-2 | Test-3 | Test-4 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Jack | M | Y | N | P | N | N | A |
| Mary | F | Y | N | P | A | P | N |
| Jim | M | Y | P | N | N | N | A |

Gender is symmetric, so I left it out. The other attributes are asymmetric: I
coded Y and P as 1, and N and A (read as *absent*) as 0. Jaccard ignores
shared 0s: **d = (r + s) / (q + r + s)** · [script](https://github.com/aabouraya/msc-ai-portfolio/blob/master/artefacts/machine-learning/jaccard/jaccard.py)

| Pair | q | r | s | Distance |
| --- | --- | --- | --- | --- |
| (Jack, Mary) | 2 | 0 | 1 | **0.33** |
| (Jack, Jim) | 1 | 1 | 1 | **0.67** |
| (Jim, Mary) | 1 | 1 | 2 | **0.75** |

Jack and Mary are the most similar; Jim and Mary the least.

**Reflection.** The task never defines A. If I code it as positive instead, the
distances become 0.60, 0.50 and 0.83, and Jack's nearest neighbour switches
from Mary to Jim. The formula is trivial; the coding decisions are what decide
the result (LO2). In a clinical setting, a silently guessed code could put a
patient in the wrong group, so I would record the assumption and confirm it
with the data owner (LO1).
