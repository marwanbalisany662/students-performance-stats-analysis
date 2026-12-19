# Statistical Results

All numbers produced by `analysis.ipynb` on the 1000-student dataset.
Pass mark = 60. Significance level α = 0.05.

## Descriptive statistics

| Subject | Mean | Median | Mode | Std Dev | Variance | Skew |
|:---|---:|---:|---:|---:|---:|---:|
| Mathematics | 66.09 | 66.0 | 65 | 15.16 | 229.92 | −0.279 |
| Reading | 69.17 | 70.0 | 72 | 14.60 | 213.17 | −0.259 |
| Writing | 68.05 | 69.0 | 74 | 15.20 | 230.91 | −0.289 |

Overall average across the three subjects: **67.77 / 100**.

Quartiles for mathematics: Q1 = 57, median = 66, Q3 = 77, IQR = 20.
Outliers (IQR rule): 8 in maths, 6 in reading, 5 in writing — all low scores, all kept.

## Group means (mathematics)

| Group | Mean |
|:---|---:|
| Male | 68.73 |
| Female | 63.63 |
| Completed prep course | 69.70 |
| No prep course | 64.08 |
| Standard lunch | 70.03 |
| Free/reduced lunch | 58.92 |
| Parental education: master's degree | 69.75 |
| Parental education: high school | 62.14 |

## Probability

| Quantity | Value |
|:---|---:|
| P(pass maths) | 0.6770 |
| P(fail maths) | 0.3230 |
| P(female ∩ passed maths) | 0.3210 |
| P(female) × P(passed) if independent | 0.3507 |
| P(pass maths \| female) | 0.6197 |
| P(pass maths \| male) | 0.7386 |
| P(pass maths \| completed course) | 0.7570 |
| P(pass maths \| no course) | 0.6324 |

Binomial, X ~ B(10, 0.677): P(X = 7) = 0.2636, P(X ≥ 8) = 0.3239, E(X) = 6.770, Var(X) = 2.187.

Normal, maths ~ N(66.09, 15.16²): P(X > 80) = 0.1795 from the model against 0.1760 in the data.
Shapiro–Wilk W = 0.9932, p < 0.001 — rejected, but with n = 1000 the test flags trivial departures
and the Q-Q plot is close to straight.

Expected value from the distribution directly: E(X) = 66.089, Var(X) = 229.69. Matches pandas.

## Inferential statistics

95 % confidence interval for the mean maths score: **[65.15, 67.03]**
(mean 66.089, s = 15.163, SE = 0.479, t crit = 1.9623, margin = 0.941).
A 100-student subsample gave [60.50, 67.40] — far wider.

| Test | Question | Statistic | p-value | Decision |
|:---|:---|:---|:---|:---|
| One-sample t | mean maths ≠ 60? | t = 12.6987 | 2.3 × 10⁻³⁴ | Reject H₀ |
| Independent t (Welch) | male vs female maths | t = 5.3980 | 8.4 × 10⁻⁸ | Reject H₀ |
| Paired t | maths vs reading | t = −10.8162 | 7.3 × 10⁻²⁶ | Reject H₀ |
| One-way ANOVA | parental education | F = 6.5216 | 5.6 × 10⁻⁶ | Reject H₀ |
| Chi-square | gender × passing | χ² = 15.6020 | 0.00008 | Reject H₀ |
| Chi-square | prep course × passing | χ² = 15.7490 | 7.2 × 10⁻⁵ | Reject H₀ |
| Independent t (Welch) | prep course on maths | t = 5.7870 | 1.0 × 10⁻⁸ | Reject H₀ |
| Independent t (Welch) | lunch type on maths | t = 11.4841 | 5.5 × 10⁻²⁸ | Reject H₀ |
| Chi-square | lunch type × passing | χ² = 71.5042 | 2.8 × 10⁻¹⁷ | Reject H₀ |

Cohen's d for the male–female maths gap is **0.341**, a small effect. Significant does not mean
large: with n = 1000 almost anything reaches significance.

Tukey HSD after the ANOVA: every significant pair involves the "high school" group against the
degree-holding groups. The higher levels do not differ significantly from each other.

## Lunch type and maths score

Lunch type stands in for family income, and it produces the largest group gap in the dataset,
so it is tested here on its own.

> H₀: μ(standard) = μ(free/reduced)   H₁: they differ   α = 0.05

| Group | n | Mean maths |
|:---|---:|---:|
| Standard | 645 | 70.03 |
| Free/reduced | 355 | 58.92 |
| **Difference** | | **11.11** |

Levene's test gives p = 0.074, so the variances are not significantly different, but Welch's
t-test is used anyway as the safer default.

| Statistic | Value |
|:---|---:|
| t | 11.4841 |
| p | 5.5 × 10⁻²⁸ |
| Cohen's d | 0.782 |

**Reject H₀.** Students on standard lunch score **11.11 marks higher** in mathematics.

The effect size is what matters here. Cohen's d = 0.782 is medium-to-large, against 0.341 for
the gender gap. The socio-economic difference is more than twice the size of the gender
difference, and it is the strongest single effect in this dataset.

The chi-square test agrees: χ² = 71.5042, df = 1, p = 2.8 × 10⁻¹⁷. Of the 645 standard-lunch
students 497 passed maths (77.1 %), against 180 of the 355 on free/reduced lunch (50.7 %).

## Correlation

| Pair | Pearson r | Spearman ρ | r² |
|:---|---:|---:|---:|
| Maths vs Reading | 0.8176 | 0.8041 | 0.6684 |
| Maths vs Writing | 0.8026 | 0.7913 | 0.6442 |
| Reading vs Writing | 0.9546 | 0.9497 | 0.9113 |

All p-values are effectively zero. Pearson and Spearman agree, so the relationships are not an
artefact of outliers.

## Caveat

The data are observational. Students chose whether to take the preparation course, and nobody
chose their family's income. Every finding here is an **association, not a causal effect**.
