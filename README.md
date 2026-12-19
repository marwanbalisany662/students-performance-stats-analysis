# Students Performance in Exams — Statistical Analysis

A group project for **Probability and Statistics**, analysing the *Students Performance in Exams*
dataset (1000 students) with descriptive statistics, probability, and inferential statistics in
Python — plus an interactive Streamlit GUI.

> This is a statistics project, not a machine-learning prediction project. Every result is
> accompanied by a written interpretation.

---

## Group members

| Name | Role |
|:---|:---|
| Marwan Muhamad | Dataset exploration & descriptive statistics |
| Bahat Hiwa  | Probability |
| Bryar Ali | Inferential statistics & GUI |

---

## Dataset

**Source:** [Students Performance in Exams](https://www.kaggle.com/datasets/spscientist/students-performance-in-exams) — Kaggle (spscientist)

- **1000 observations**, **8 variables**
- **0 missing values**, **0 duplicate records**

| Variable | Type | Description |
|:---|:---|:---|
| `gender` | Categorical | female / male |
| `race/ethnicity` | Categorical | group A – group E (anonymised) |
| `parental level of education` | Categorical (ordinal) | highest level reached by a parent |
| `lunch` | Categorical | standard / free-reduced |
| `test preparation course` | Categorical | completed / none |
| `math score` | Numerical (0–100) | mark in mathematics |
| `reading score` | Numerical (0–100) | mark in reading |
| `writing score` | Numerical (0–100) | mark in writing |

---

## Repository structure

```
students-performance-stats-analysis/
├── README.md               this file
├── requirements.txt        Python dependencies
├── .gitignore
├── dataset/
│   └── StudentsPerformance.csv
├── analysis.ipynb          full statistical analysis (v1.0)
├── app.py                  interactive Streamlit GUI (v2.0)
├── report.pdf              final written report
├── presentation.pptx       slides
├── 01_histogram.png ...    generated charts
└── gui_tab1.png ...        GUI screenshots
```

---

## Quick start

```bash
# 1. clone the repository
git clone https://github.com/marwanbalisany662/students-performance-stats-analysis.git
cd students-performance-stats-analysis

# 2. install dependencies
pip install -r requirements.txt

# 3. run the statistical analysis
python -m jupyter notebook analysis.ipynb

# 4. launch the interactive GUI
python -m streamlit run app.py
```

The GUI opens automatically at <http://localhost:8501>.

---

## Interactive GUI (v2.0)

Built with **Streamlit**. Four tabs, with global controls in the sidebar for the pass mark, the
significance level α (0.01 / 0.05 / 0.10), and filters on gender, parental education, lunch and
test preparation — every statistic on every tab recomputes live.

### Tab 1 — Data Explorer
Dataset preview with an adjustable row count, summary table, per-variable inspector (numerical →
mean/median/SD/range plus a histogram; categorical → frequency table plus a bar chart), an IQR-based
outlier filter, and a CSV download of the filtered data.

![Data Explorer](gui_tab1.png)

### Tab 2 — Descriptive & Visuals
Full descriptive table (mean, median, mode, range, variance, SD, quartiles, IQR, skewness) and five
dynamic chart types — **histogram** (adjustable bins, optional split by category), **box plot**
(grouped by any categorical variable), **bar chart**, **scatter plot** (with fitted line and live
r²), and **correlation heatmap** (Pearson or Spearman). Every chart is downloadable as PNG.

![Descriptive & Visuals](gui_tab2.png)

### Tab 3 — Probability Calculator
Computes **basic** and **complementary** probabilities, **joint** probability (with an independence
check), **conditional** probability (with the formula shown step by step), the **binomial**
distribution (adjustable n, p, k, with E(X), Var(X) and a PMF plot), and the **normal**
distribution (one- and two-sided areas, z-scores, model vs observed comparison, shaded curve).

![Probability Calculator](gui_tab3.png)

### Tab 4 — Hypothesis Testing Lab
Seven procedures with live p-value interpretation: **one-sample t-test**, **independent t-test**
(with Levene's test and Cohen's d), **paired t-test**, **one-way ANOVA** (with Tukey HSD post-hoc),
**chi-square test of independence** (observed and expected frequencies, Cramér's V), **Pearson &
Spearman correlation**, and **confidence intervals** at 90 / 95 / 99 %.

![Hypothesis Testing Lab](gui_tab4.png)

---

## Charts from the notebook

| File | Figure |
|:---|:---|
| `01_histogram.png` | Score distributions for the three subjects |
| `02_boxplot.png` | Box plots and outliers |
| `03_barchart.png` | Averages by gender and parental education |
| `04_scatter.png` | Maths vs reading, with fitted line |
| `05_heatmap.png` | Correlation heatmap |
| `06_normal.png` | Normal curve fit and Q-Q plot |
| `07_prep.png` | Maths score by test preparation course |

---

## Key findings

| Finding | Evidence |
|:---|:---|
| Overall average score is **67.77 / 100** | 95 % CI for maths: **[65.15, 67.03]** |
| Mathematics is the weakest subject (66.09) | Paired t-test: *t* = −10.82, *p* < 0.001 |
| Males score higher in maths; females in reading & writing | Welch *t* = 5.40, *p* < 0.001 (*d* = 0.34, small) |
| Test preparation is associated with higher scores in all subjects | *t* = 5.79, *p* < 0.001 (maths, +5.6 marks) |
| Parental education is associated with performance | ANOVA *F* = 6.52, *p* < 0.001 |
| Lunch type shows the largest gap (~11 marks in maths) | Welch *t* = 11.48, *p* < 0.001 (*d* = 0.78, medium-large) |
| All three subjects strongly correlated | *r* = 0.80 to 0.96, all *p* < 0.001 |
| Scores are approximately normal | P(>80): model 17.95 % vs data 17.60 % |

> **Important:** the data are observational, so these are **associations, not causal effects**.

---

## Analysis contents

**`analysis.ipynb`**

1. **Dataset exploration** — source, structure, variable types, missing values, duplicates
2. **Descriptive statistics** — central tendency, dispersion, quartiles & percentiles, outliers,
   group comparisons, five required visualisations
3. **Probability** — simple, complementary, joint and conditional probability; binomial
   distribution; normal distribution with Q-Q plot and Shapiro–Wilk test; expected value & variance
4. **Inferential statistics** — population vs sample, random sampling, 95 % confidence interval,
   five hypothesis tests (one-sample t, independent t, paired t, one-way ANOVA with Tukey post-hoc,
   chi-square), Pearson & Spearman correlation
5. **Research questions** — eight questions answered with the computed results
6. **Final analysis and discussion** — findings, subject comparison, associated factors,
   limitations, conclusions

---

## Statistical methods and why they were chosen

### Probability

A student "passes" a subject at 60 or above. The dataset defines no pass mark, so this is our own
threshold, and every probability below depends on it.

- **Simple and complementary** — P(pass) counted directly as a relative frequency, P(fail) as
  1 − P(pass).
- **Joint** — P(female ∩ passed), compared against P(female) × P(passed) to check independence.
  The two differ, which is the first sign the events are related.
- **Conditional** — P(A|B) = P(A ∩ B) / P(B). Used to ask how knowing one thing about a student
  changes the chance they passed.
- **Binomial** — applies because drawing 10 students gives a fixed number of independent trials,
  two outcomes each, and the same probability every time.
- **Normal** — the three score distributions are bell-shaped, so a normal model was fitted and
  checked against the real proportions. It agrees to within half a percentage point.

### Choosing a hypothesis test

| Situation | Test used | Why |
|:---|:---|:---|
| One mean against a fixed value | One-sample t | Compares a sample mean to a constant |
| Two independent groups | Welch's t | Does not assume the two variances are equal |
| Two scores from the same student | Paired t | The samples are not independent |
| More than two groups | One-way ANOVA | Avoids inflating false positives from repeated t-tests |
| Two categorical variables | Chi-square | Both variables are categories, not numbers |
| Two numeric variables | Pearson and Spearman | Pearson for linear, Spearman as an outlier-robust check |

Levene's test was run before each two-group comparison to check the equal-variance assumption.
Welch's t-test was used regardless, as the safer default.

### Effect size

Every significant result is reported with Cohen's *d* where it applies. With n = 1000 almost any
difference reaches significance, so the p-value alone is not enough. The gender gap in maths is
significant at *p* < 0.001 but *d* = 0.341, a small effect. The lunch-type gap is *d* = 0.782,
more than twice as large.

---

## Branching strategy

```
main                                 clean, working, tagged releases
├── feature/eda-descriptive          dataset exploration + descriptive statistics
├── feature/probability-inferential  probability + hypothesis testing
└── feature/gui-app                  Streamlit GUI (v2.0)
```

Feature branches are merged into `main` via Pull Requests.

## Releases

| Tag | Contents |
|:---|:---|
| `v1.0-notebook` | Core statistical analysis notebook |
| `v2.0-gui` | Interactive Streamlit GUI |

---

## Requirements

Python 3.9 or newer. See `requirements.txt`:

```
pandas
numpy
scipy
matplotlib
seaborn
statsmodels
streamlit
jupyter
```

---

## Deliverables

| Item | File |
|:---|:---|
| Statistical analysis | `analysis.ipynb` |
| Final report | `report.pdf` |
| Presentation | `presentation.pptx` |
| Interactive GUI | `app.py` |

---

## License

Academic coursework. Dataset © its original Kaggle author.
