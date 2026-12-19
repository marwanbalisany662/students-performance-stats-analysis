"""
generate_charts.py

Regenerates the seven chart images used in the report and the README.
Run it from the project folder:

    python generate_charts.py

It reads dataset/StudentsPerformance.csv and writes the PNG files next to
this script, overwriting them if they already exist.
"""

import matplotlib
matplotlib.use("Agg")          # no window, just write files

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from scipy import stats

sns.set_theme(style="whitegrid")

CSV = "dataset/StudentsPerformance.csv"
DPI = 130
COLORS = ["#4C72B0", "#DD8452", "#55A868"]


def load():
    df = pd.read_csv(CSV)
    df.columns = [c.strip().lower().replace(" ", "_").replace("/", "_") for c in df.columns]
    df["average_score"] = df[["math_score", "reading_score", "writing_score"]].mean(axis=1)
    return df


df = load()
subjects = ["math_score", "reading_score", "writing_score"]
print("loaded", len(df), "rows")


# 01 - histograms
fig, ax = plt.subplots(1, 3, figsize=(13, 3.6))
for i, s in enumerate(subjects):
    ax[i].hist(df[s], bins=20, color=COLORS[i], edgecolor="white")
    ax[i].axvline(df[s].mean(), color="black", ls="--", lw=1.2,
                  label="mean=%.1f" % df[s].mean())
    ax[i].set_title(s.replace("_", " ").title())
    ax[i].set_xlabel("Score")
    ax[i].legend(fontsize=8)
ax[0].set_ylabel("Frequency")
plt.tight_layout()
plt.savefig("01_histogram.png", dpi=DPI)
plt.close()
print("01_histogram.png")


# 02 - box plot
fig, ax = plt.subplots(figsize=(7.5, 4.2))
sns.boxplot(data=df[subjects], palette=COLORS, ax=ax)
ax.set_xticklabels(["Math", "Reading", "Writing"])
ax.set_ylabel("Score")
ax.set_title("Score Distribution and Outliers by Subject")
plt.tight_layout()
plt.savefig("02_boxplot.png", dpi=DPI)
plt.close()
print("02_boxplot.png")


# 03 - bar charts
fig, ax = plt.subplots(1, 2, figsize=(12, 4.2))
df.groupby("gender")[subjects].mean().plot(kind="bar", ax=ax[0], color=COLORS, rot=0)
ax[0].set_title("Average Score by Gender")
ax[0].set_ylabel("Mean score")
ax[0].legend(fontsize=8)

(df.groupby("parental_level_of_education").math_score.mean()
   .sort_values().plot(kind="barh", ax=ax[1], color="#4C72B0"))
ax[1].set_title("Average Math Score by Parental Education")
ax[1].set_xlabel("Mean math score")
plt.tight_layout()
plt.savefig("03_barchart.png", dpi=DPI)
plt.close()
print("03_barchart.png")


# 04 - scatter
fig, ax = plt.subplots(figsize=(6.4, 4.6))
sns.scatterplot(data=df, x="math_score", y="reading_score", hue="gender",
                alpha=.6, ax=ax, palette=["#DD8452", "#4C72B0"])
slope, intercept = np.polyfit(df.math_score, df.reading_score, 1)
xs = np.linspace(df.math_score.min(), df.math_score.max(), 50)
r = stats.pearsonr(df.math_score, df.reading_score)[0]
ax.plot(xs, slope * xs + intercept, "k--", lw=1.4, label="fit (r=%.3f)" % r)
ax.set_title("Math vs Reading Score")
ax.legend(fontsize=8)
plt.tight_layout()
plt.savefig("04_scatter.png", dpi=DPI)
plt.close()
print("04_scatter.png")


# 05 - heatmap
fig, ax = plt.subplots(figsize=(5.2, 4.2))
sns.heatmap(df[subjects].corr(), annot=True, fmt=".3f", cmap="Blues", vmin=0, vmax=1,
            xticklabels=["Math", "Read", "Write"],
            yticklabels=["Math", "Read", "Write"], ax=ax)
ax.set_title("Correlation Heatmap")
plt.tight_layout()
plt.savefig("05_heatmap.png", dpi=DPI)
plt.close()
print("05_heatmap.png")


# 06 - normal fit and Q-Q plot
fig, ax = plt.subplots(1, 2, figsize=(11, 4))
mu, sd = df.math_score.mean(), df.math_score.std(ddof=1)
ax[0].hist(df.math_score, bins=25, density=True, color="#4C72B0", alpha=.65, edgecolor="white")
xs = np.linspace(0, 100, 200)
ax[0].plot(xs, stats.norm.pdf(xs, mu, sd), "r-", lw=2,
           label="N(%.1f, %.1f$^2$)" % (mu, sd))
ax[0].set_title("Math Score vs Normal Distribution")
ax[0].set_xlabel("Math score")
ax[0].legend(fontsize=8)
stats.probplot(df.math_score, dist="norm", plot=ax[1])
ax[1].set_title("Q-Q Plot - Math Score")
plt.tight_layout()
plt.savefig("06_normal.png", dpi=DPI)
plt.close()
print("06_normal.png")


# 07 - test preparation course
fig, ax = plt.subplots(figsize=(7, 4.2))
sns.boxplot(data=df, x="test_preparation_course", y="math_score",
            hue="test_preparation_course", palette=["#55A868", "#C44E52"],
            legend=False, ax=ax)
ax.set_title("Math Score by Test Preparation Course")
ax.set_xlabel("")
plt.tight_layout()
plt.savefig("07_prep.png", dpi=DPI)
plt.close()
print("07_prep.png")

print("done - 7 charts written")
