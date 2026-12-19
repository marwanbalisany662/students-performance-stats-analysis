"""
Students Performance in Exams — Interactive Statistical Analysis GUI (v2.0)
Probability and Statistics — Group Project

Run with:   streamlit run app.py
"""

import io

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import streamlit as st
from scipy import stats

# ----------------------------------------------------------------------------
# Page configuration
# ----------------------------------------------------------------------------
st.set_page_config(
    page_title="Students Performance — Statistical Analysis",
    page_icon="📊",
    layout="wide",
)

sns.set_theme(style="whitegrid")
SUBJECTS = ["math_score", "reading_score", "writing_score"]
PALETTE = ["#4C72B0", "#DD8452", "#55A868"]


# ----------------------------------------------------------------------------
# Data loading
# ----------------------------------------------------------------------------
@st.cache_data
def load_data(path="dataset/StudentsPerformance.csv", pass_mark=60):
    df = pd.read_csv(path)
    df.columns = [c.strip().lower().replace(" ", "_").replace("/", "_") for c in df.columns]
    df["average_score"] = df[SUBJECTS].mean(axis=1)
    df["passed_math"] = (df["math_score"] >= pass_mark).astype(int)
    df["passed_all"] = (df[SUBJECTS] >= pass_mark).all(axis=1).astype(int)
    return df


def verdict(p, alpha):
    """Return a readable decision string for a p-value."""
    if p < alpha:
        return (f"**p = {p:.4g} < α = {alpha}** → **Reject H₀.** "
                f"The result is statistically significant.")
    return (f"**p = {p:.4g} ≥ α = {alpha}** → **Fail to reject H₀.** "
            f"There is not enough evidence of an effect.")


def fig_download(fig, name):
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=150, bbox_inches="tight")
    st.download_button("⬇ Download this chart (PNG)", buf.getvalue(),
                       file_name=name, mime="image/png")


# ----------------------------------------------------------------------------
# Sidebar
# ----------------------------------------------------------------------------
st.sidebar.title("⚙️ Settings")

pass_mark = st.sidebar.slider("Pass mark (score ≥)", 40, 80, 60, 5,
                              help="A student 'passes' a subject at or above this score.")
alpha = st.sidebar.selectbox("Significance level α", [0.01, 0.05, 0.10], index=1)

try:
    df_full = load_data(pass_mark=pass_mark)
except FileNotFoundError:
    st.error("`dataset/StudentsPerformance.csv` not found. "
             "Place the CSV in a `dataset/` folder next to `app.py`.")
    st.stop()

st.sidebar.markdown("---")
st.sidebar.subheader("Filters")

g_sel = st.sidebar.multiselect("Gender", sorted(df_full.gender.unique()),
                               default=sorted(df_full.gender.unique()))
p_sel = st.sidebar.multiselect("Parental education",
                               sorted(df_full.parental_level_of_education.unique()),
                               default=sorted(df_full.parental_level_of_education.unique()))
l_sel = st.sidebar.multiselect("Lunch", sorted(df_full.lunch.unique()),
                               default=sorted(df_full.lunch.unique()))
t_sel = st.sidebar.multiselect("Test preparation",
                               sorted(df_full.test_preparation_course.unique()),
                               default=sorted(df_full.test_preparation_course.unique()))

df = df_full[
    df_full.gender.isin(g_sel)
    & df_full.parental_level_of_education.isin(p_sel)
    & df_full.lunch.isin(l_sel)
    & df_full.test_preparation_course.isin(t_sel)
]

st.sidebar.markdown("---")
st.sidebar.metric("Rows after filtering", f"{len(df)} / {len(df_full)}")

if len(df) < 10:
    st.warning("Fewer than 10 rows match the filters. Widen them to get meaningful statistics.")
    st.stop()

# ----------------------------------------------------------------------------
# Header
# ----------------------------------------------------------------------------
st.title("📊 Students Performance in Exams")
st.caption("Interactive statistical analysis — Probability and Statistics group project (v2.0)")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Students", len(df))
c2.metric("Mean math", f"{df.math_score.mean():.2f}")
c3.metric("Mean reading", f"{df.reading_score.mean():.2f}")
c4.metric("Mean writing", f"{df.writing_score.mean():.2f}")

tab1, tab2, tab3, tab4 = st.tabs([
    "📁 Data Explorer",
    "📈 Descriptive & Visuals",
    "🎲 Probability Calculator",
    "🧪 Hypothesis Testing Lab",
])


# ============================================================================
# TAB 1 — DATA EXPLORER
# ============================================================================
with tab1:
    st.header("Data explorer")

    st.subheader("Dataset preview")
    n_rows = st.slider("Rows to show", 5, 100, 15, key="preview_rows")
    st.dataframe(df.head(n_rows), use_container_width=True)

    st.subheader("Dataset summary")
    a, b = st.columns(2)
    with a:
        st.markdown(f"""
- **Observations:** {len(df)}
- **Variables:** 8 original (+3 derived)
- **Numerical:** `math_score`, `reading_score`, `writing_score`
- **Categorical:** `gender`, `race_ethnicity`, `parental_level_of_education`,
  `lunch`, `test_preparation_course`
- **Missing values:** {int(df.isna().sum().sum())}
- **Duplicate rows:** {int(df.duplicated().sum())}
- **Source:** Kaggle — *Students Performance in Exams* (spscientist)
        """)
    with b:
        st.markdown("**Summary statistics (numerical variables)**")
        st.dataframe(df[SUBJECTS].describe().round(2), use_container_width=True)

    st.subheader("Variable selector")
    var = st.selectbox("Inspect a variable", list(df.columns[:8]), key="var_sel")
    if var in SUBJECTS:
        x = df[var]
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Mean", f"{x.mean():.2f}")
        m2.metric("Median", f"{x.median():.1f}")
        m3.metric("Std dev", f"{x.std(ddof=1):.2f}")
        m4.metric("Range", f"{int(x.max() - x.min())}")
        fig, ax = plt.subplots(figsize=(8, 3.2))
        ax.hist(x, bins=20, color="#4C72B0", edgecolor="white")
        ax.axvline(x.mean(), color="black", ls="--", label=f"mean = {x.mean():.1f}")
        ax.set_xlabel(var); ax.set_ylabel("Count"); ax.legend()
        st.pyplot(fig)
    else:
        vc = df[var].value_counts()
        st.dataframe(pd.DataFrame({"Count": vc, "Percent": (100 * vc / len(df)).round(2)}),
                     use_container_width=True)
        fig, ax = plt.subplots(figsize=(8, 3.2))
        vc.plot(kind="bar", ax=ax, color="#4C72B0", rot=30)
        ax.set_ylabel("Count")
        st.pyplot(fig)

    st.subheader("Outlier filter (IQR method)")
    out_sub = st.selectbox("Subject", SUBJECTS, key="out_sub")
    q1, q3 = df[out_sub].quantile(.25), df[out_sub].quantile(.75)
    iqr = q3 - q1
    lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    mask = (df[out_sub] < lo) | (df[out_sub] > hi)
    o1, o2, o3 = st.columns(3)
    o1.metric("Lower fence", f"{lo:.1f}")
    o2.metric("Upper fence", f"{hi:.1f}")
    o3.metric("Outliers found", int(mask.sum()))
    if mask.sum():
        st.dataframe(df.loc[mask].sort_values(out_sub), use_container_width=True)
    else:
        st.info("No outliers in the current selection.")

    st.download_button("⬇ Download filtered data (CSV)",
                       df.to_csv(index=False).encode(),
                       "filtered_students.csv", "text/csv")


# ============================================================================
# TAB 2 — DESCRIPTIVE & VISUALS
# ============================================================================
with tab2:
    st.header("Descriptive Statistics & Visualisations")

    st.subheader("Full descriptive table")
    rows = []
    for s in SUBJECTS:
        x = df[s]
        q1, q3 = x.quantile(.25), x.quantile(.75)
        rows.append({
            "Subject": s.replace("_score", "").title(),
            "Mean": round(x.mean(), 2), "Median": x.median(), "Mode": x.mode()[0],
            "Range": int(x.max() - x.min()),
            "Variance": round(x.var(ddof=1), 2), "Std Dev": round(x.std(ddof=1), 2),
            "Q1": q1, "Q3": q3, "IQR": q3 - q1, "Skew": round(x.skew(), 3),
        })
    st.dataframe(pd.DataFrame(rows).set_index("Subject"), use_container_width=True)

    st.markdown("---")
    chart = st.radio("Choose a visualisation",
                     ["Histogram", "Box Plot", "Bar Chart", "Scatter Plot", "Correlation Heatmap"],
                     horizontal=True)

    if chart == "Histogram":
        c = st.columns(2)
        sub = c[0].selectbox("Subject", SUBJECTS, key="h_sub")
        bins = c[1].slider("Number of bins", 5, 50, 20, key="h_bins")
        split = st.checkbox("Split by a categorical variable", key="h_split")
        fig, ax = plt.subplots(figsize=(9, 4.5))
        if split:
            by = st.selectbox("Split by", ["gender", "lunch", "test_preparation_course",
                                           "parental_level_of_education"], key="h_by")
            for i, (lab, grp) in enumerate(df.groupby(by)):
                ax.hist(grp[sub], bins=bins, alpha=.55, label=str(lab))
            ax.legend(fontsize=8)
        else:
            ax.hist(df[sub], bins=bins, color="#4C72B0", edgecolor="white")
            ax.axvline(df[sub].mean(), color="black", ls="--", label=f"mean = {df[sub].mean():.1f}")
            ax.legend()
        ax.set_xlabel(sub); ax.set_ylabel("Number of students")
        ax.set_title(f"Distribution of {sub.replace('_', ' ')}")
        st.pyplot(fig); fig_download(fig, "histogram.png")

    elif chart == "Box Plot":
        by = st.selectbox("Group by", ["(none — all subjects)", "gender", "lunch",
                                       "test_preparation_course",
                                       "parental_level_of_education", "race_ethnicity"],
                          key="b_by")
        fig, ax = plt.subplots(figsize=(9, 4.8))
        if by.startswith("("):
            sns.boxplot(data=df[SUBJECTS], palette=PALETTE, ax=ax)
            ax.set_xticklabels(["Math", "Reading", "Writing"])
            ax.set_title("Score distribution by subject")
        else:
            sub = st.selectbox("Subject", SUBJECTS, key="b_sub")
            sns.boxplot(data=df, x=by, y=sub, hue=by, legend=False, ax=ax)
            ax.set_title(f"{sub.replace('_', ' ').title()} by {by.replace('_', ' ')}")
            plt.xticks(rotation=20)
        ax.set_ylabel("Score")
        st.pyplot(fig); fig_download(fig, "boxplot.png")

    elif chart == "Bar Chart":
        by = st.selectbox("Group by", ["gender", "lunch", "test_preparation_course",
                                       "parental_level_of_education", "race_ethnicity"],
                          key="bar_by")
        fig, ax = plt.subplots(figsize=(9.5, 4.8))
        means = df.groupby(by)[SUBJECTS].mean()
        means.plot(kind="bar", ax=ax, color=PALETTE, rot=20)
        ax.set_ylabel("Mean score")
        ax.set_title(f"Average score by {by.replace('_', ' ')}")
        ax.legend(fontsize=8)
        st.pyplot(fig); fig_download(fig, "barchart.png")
        st.dataframe(means.round(2), use_container_width=True)

    elif chart == "Scatter Plot":
        c = st.columns(3)
        xv = c[0].selectbox("X axis", SUBJECTS, index=0, key="s_x")
        yv = c[1].selectbox("Y axis", SUBJECTS, index=1, key="s_y")
        hue = c[2].selectbox("Colour by", ["(none)", "gender", "lunch",
                                           "test_preparation_course"], key="s_h")
        fig, ax = plt.subplots(figsize=(8, 5))
        sns.scatterplot(data=df, x=xv, y=yv, alpha=.6,
                        hue=None if hue == "(none)" else hue, ax=ax)
        if xv != yv:
            sl, ic = np.polyfit(df[xv], df[yv], 1)
            xs = np.linspace(df[xv].min(), df[xv].max(), 50)
            r = stats.pearsonr(df[xv], df[yv])[0]
            ax.plot(xs, sl * xs + ic, "k--", lw=1.5, label=f"fit (r = {r:.3f})")
            ax.legend(fontsize=8)
            st.info(f"Pearson r = **{r:.4f}** → r² = **{r**2:.4f}** "
                    f"({r**2*100:.1f}% of the variation in {yv} explained by {xv}).")
        ax.set_title(f"{xv} vs {yv}")
        st.pyplot(fig); fig_download(fig, "scatter.png")

    else:  # heatmap
        method = st.radio("Correlation method", ["pearson", "spearman"], horizontal=True)
        corr = df[SUBJECTS].corr(method=method)
        fig, ax = plt.subplots(figsize=(6, 4.8))
        sns.heatmap(corr, annot=True, fmt=".3f", cmap="Blues", vmin=0, vmax=1,
                    xticklabels=["Math", "Read", "Write"],
                    yticklabels=["Math", "Read", "Write"], ax=ax)
        ax.set_title(f"{method.title()} correlation heatmap")
        st.pyplot(fig); fig_download(fig, "heatmap.png")
        st.dataframe(corr.round(4), use_container_width=True)


# ============================================================================
# TAB 3 — PROBABILITY CALCULATOR
# ============================================================================
with tab3:
    st.header("Probability Calculator")
    st.caption(f"A student 'passes' with a score ≥ **{pass_mark}** (set in the sidebar).")

    mode = st.radio("Type of probability", [
        "Basic & complementary", "Joint", "Conditional", "Binomial", "Normal"],
        horizontal=True)

    # ---- basic ----
    if mode == "Basic & complementary":
        sub = st.selectbox("Subject", SUBJECTS, key="p_sub")
        passed = (df[sub] >= pass_mark)
        p = passed.mean()
        a, b = st.columns(2)
        a.metric("P(pass)", f"{p:.4f}", f"{p*100:.2f}%")
        b.metric("P(fail) — complement", f"{1-p:.4f}", f"{(1-p)*100:.2f}%")
        st.latex(rf"P(\text{{pass}}) = \frac{{{int(passed.sum())}}}{{{len(df)}}} = {p:.4f}")
        st.latex(rf"P(\text{{fail}}) = 1 - P(\text{{pass}}) = {1-p:.4f}")
        st.success(f"If one student is chosen at random, there is a **{p*100:.2f}% chance** "
                   f"they passed {sub.replace('_score','')}.")

    # ---- joint ----
    elif mode == "Joint":
        c = st.columns(2)
        catvar = c[0].selectbox("Event A — category", ["gender", "lunch",
                                                       "test_preparation_course",
                                                       "parental_level_of_education"], key="j_v")
        catval = c[1].selectbox("Event A — value", sorted(df[catvar].unique()), key="j_val")
        sub = st.selectbox("Event B — passed which subject?", SUBJECTS, key="j_sub")

        A = df[catvar] == catval
        B = df[sub] >= pass_mark
        pA, pB, pAB = A.mean(), B.mean(), (A & B).mean()

        m = st.columns(3)
        m[0].metric("P(A)", f"{pA:.4f}")
        m[1].metric("P(B)", f"{pB:.4f}")
        m[2].metric("P(A ∩ B)", f"{pAB:.4f}")
        st.latex(rf"P(A \cap B) = \frac{{{int((A&B).sum())}}}{{{len(df)}}} = {pAB:.4f}")
        st.markdown(f"If A and B were **independent** we would expect "
                    f"P(A)×P(B) = **{pA*pB:.4f}**; the actual value is **{pAB:.4f}**.")
        if abs(pAB - pA * pB) < 0.01:
            st.info("These are very close — the events look roughly independent.")
        else:
            st.warning("These differ noticeably — the events appear **dependent**. "
                       "Confirm with a chi-square test in the Hypothesis tab.")

    # ---- conditional ----
    elif mode == "Conditional":
        c = st.columns(2)
        catvar = c[0].selectbox("Condition on — variable", ["gender", "lunch",
                                                            "test_preparation_course",
                                                            "parental_level_of_education"],
                                key="c_v")
        catval = c[1].selectbox("Condition on — value", sorted(df[catvar].unique()), key="c_val")
        sub = st.selectbox("Probability of passing", SUBJECTS, key="c_sub")

        B = df[catvar] == catval
        A = df[sub] >= pass_mark
        pB = B.mean(); pAB = (A & B).mean()
        pcond = pAB / pB if pB > 0 else float("nan")

        st.latex(r"P(A \mid B) = \frac{P(A \cap B)}{P(B)}")
        st.latex(rf"P(\text{{pass}} \mid {catval}) = \frac{{{pAB:.4f}}}{{{pB:.4f}}} = {pcond:.4f}")
        m = st.columns(3)
        m[0].metric("P(pass | condition)", f"{pcond:.4f}")
        m[1].metric("P(pass) overall", f"{A.mean():.4f}")
        m[2].metric("Change", f"{(pcond - A.mean())*100:+.2f} pts")
        st.success(f"Among **{catval}** students, **{pcond*100:.2f}%** passed "
                   f"{sub.replace('_score','')}, compared with **{A.mean()*100:.2f}%** overall.")

    # ---- binomial ----
    elif mode == "Binomial":
        sub = st.selectbox("Subject", SUBJECTS, key="bi_sub")
        p_emp = (df[sub] >= pass_mark).mean()
        c = st.columns(3)
        n_tr = c[0].number_input("n — number of students", 1, 100, 10)
        p_use = c[1].number_input("p — probability of passing", 0.0, 1.0,
                                  float(round(p_emp, 4)), 0.01, format="%.4f")
        k = c[2].number_input("k — successes", 0, int(n_tr), min(7, int(n_tr)))

        pmf = stats.binom.pmf(k, n_tr, p_use)
        cdf = stats.binom.cdf(k, n_tr, p_use)
        st.latex(rf"P(X = k) = \binom{{n}}{{k}} p^k (1-p)^{{n-k}}")
        m = st.columns(4)
        m[0].metric("P(X = k)", f"{pmf:.4f}")
        m[1].metric("P(X ≤ k)", f"{cdf:.4f}")
        m[2].metric("P(X ≥ k)", f"{1 - stats.binom.cdf(k-1, n_tr, p_use):.4f}")
        m[3].metric("E(X) = np", f"{n_tr*p_use:.3f}")
        st.caption(f"Var(X) = np(1−p) = **{n_tr*p_use*(1-p_use):.3f}**,  "
                   f"SD = **{np.sqrt(n_tr*p_use*(1-p_use)):.3f}**")

        ks = np.arange(0, int(n_tr) + 1)
        fig, ax = plt.subplots(figsize=(9, 4))
        cols = ["#C44E52" if i == k else "#4C72B0" for i in ks]
        ax.bar(ks, stats.binom.pmf(ks, n_tr, p_use), color=cols, edgecolor="white")
        ax.axvline(n_tr * p_use, color="black", ls="--", label=f"E(X) = {n_tr*p_use:.2f}")
        ax.set_xlabel("Number of successes"); ax.set_ylabel("Probability")
        ax.set_title(f"Binomial B(n={int(n_tr)}, p={p_use:.3f})"); ax.legend()
        st.pyplot(fig)
        st.info(f"Out of {int(n_tr)} randomly chosen students we expect about "
                f"**{n_tr*p_use:.2f}** to pass; the chance of exactly {int(k)} is **{pmf*100:.2f}%**.")

    # ---- normal ----
    else:
        sub = st.selectbox("Subject", SUBJECTS, key="n_sub")
        mu, sd = df[sub].mean(), df[sub].std(ddof=1)
        st.caption(f"Fitted model: X ~ N(μ = {mu:.2f}, σ = {sd:.2f})")

        kind = st.radio("Probability of", ["X > value", "X < value", "a < X < b"], horizontal=True)
        if kind == "a < X < b":
            c = st.columns(2)
            a_ = c[0].number_input("a", 0.0, 100.0, 60.0)
            b_ = c[1].number_input("b", 0.0, 100.0, 80.0)
            prob = stats.norm.cdf(b_, mu, sd) - stats.norm.cdf(a_, mu, sd)
            label = f"P({a_:.0f} < X < {b_:.0f})"
            shade = (a_, b_)
        else:
            v = st.number_input("value", 0.0, 100.0, 80.0)
            if kind.startswith("X >"):
                prob = 1 - stats.norm.cdf(v, mu, sd); label = f"P(X > {v:.0f})"
                shade = (v, 100)
            else:
                prob = stats.norm.cdf(v, mu, sd); label = f"P(X < {v:.0f})"
                shade = (0, v)
            st.latex(rf"z = \frac{{{v:.0f} - {mu:.2f}}}{{{sd:.2f}}} = {(v-mu)/sd:.4f}")

        emp = ((df[sub] > shade[0]) & (df[sub] < shade[1])).mean()
        m = st.columns(2)
        m[0].metric(f"{label} — normal model", f"{prob:.4f}", f"{prob*100:.2f}%")
        m[1].metric(f"{label} — actual data", f"{emp:.4f}", f"{emp*100:.2f}%")

        fig, ax = plt.subplots(figsize=(9, 4))
        xs = np.linspace(0, 100, 400)
        ax.plot(xs, stats.norm.pdf(xs, mu, sd), "b-", lw=2)
        xf = np.linspace(max(0, shade[0]), min(100, shade[1]), 200)
        ax.fill_between(xf, stats.norm.pdf(xf, mu, sd), color="#4C72B0", alpha=.45)
        ax.hist(df[sub], bins=25, density=True, color="gray", alpha=.25, edgecolor="white")
        ax.set_title(f"{label} = {prob:.4f}"); ax.set_xlabel(sub)
        st.pyplot(fig)
        if abs(prob - emp) < 0.03:
            st.success("The normal model and the real data agree closely — "
                       "the normal distribution is a good fit here.")


# ============================================================================
# TAB 4 — HYPOTHESIS TESTING LAB
# ============================================================================
with tab4:
    st.header("Hypothesis Testing Lab")
    st.caption(f"Significance level **α = {alpha}** (change it in the sidebar).")

    test = st.selectbox("Choose a test", [
        "One-Sample t-Test",
        "Independent t-Test",
        "Paired t-Test",
        "One-Way ANOVA",
        "Chi-Square Test of Independence",
        "Correlation (Pearson & Spearman)",
        "Confidence Interval",
    ])

    # ---- one sample ----
    if test == "One-Sample t-Test":
        c = st.columns(2)
        sub = c[0].selectbox("Variable", SUBJECTS, key="t1_s")
        mu0 = c[1].number_input("Test value μ₀", 0.0, 100.0, 60.0)
        st.markdown(f"**H₀:** μ = {mu0:g}   |   **H₁:** μ ≠ {mu0:g}")
        t, p = stats.ttest_1samp(df[sub], mu0)
        m = st.columns(4)
        m[0].metric("Sample mean", f"{df[sub].mean():.4f}")
        m[1].metric("t-statistic", f"{t:.4f}")
        m[2].metric("df", len(df) - 1)
        m[3].metric("p-value", f"{p:.3e}")
        (st.success if p < alpha else st.warning)(verdict(p, alpha))
        if p < alpha:
            d = "higher" if df[sub].mean() > mu0 else "lower"
            st.markdown(f"The mean **{sub.replace('_score','')}** score "
                        f"({df[sub].mean():.2f}) is significantly **{d}** than {mu0:g}.")

    # ---- independent ----
    elif test == "Independent t-Test":
        c = st.columns(2)
        sub = c[0].selectbox("Variable", SUBJECTS, key="t2_s")
        grp = c[1].selectbox("Grouping variable", ["gender", "lunch",
                                                   "test_preparation_course"], key="t2_g")
        levels = sorted(df[grp].unique())
        if len(levels) != 2:
            st.error("This test needs exactly two groups. Adjust the sidebar filters.")
        else:
            g1 = df[df[grp] == levels[0]][sub]
            g2 = df[df[grp] == levels[1]][sub]
            eq = st.checkbox("Assume equal variances (Student's t)", value=False)
            lv, lp = stats.levene(g1, g2)
            st.caption(f"Levene's test for equal variances: p = {lp:.4f} → variances "
                       f"{'differ' if lp < alpha else 'are not significantly different'}. "
                       f"{'Welch (unequal) is the safer default.' if not eq else ''}")
            st.markdown(f"**H₀:** μ({levels[0]}) = μ({levels[1]})   |   **H₁:** they differ")
            t, p = stats.ttest_ind(g1, g2, equal_var=eq)
            pooled = np.sqrt(((len(g1)-1)*g1.var(ddof=1) + (len(g2)-1)*g2.var(ddof=1)) /
                             (len(g1)+len(g2)-2))
            d = (g1.mean() - g2.mean()) / pooled
            m = st.columns(4)
            m[0].metric(f"{levels[0]} mean", f"{g1.mean():.2f}", f"n = {len(g1)}")
            m[1].metric(f"{levels[1]} mean", f"{g2.mean():.2f}", f"n = {len(g2)}")
            m[2].metric("t-statistic", f"{t:.4f}")
            m[3].metric("p-value", f"{p:.3e}")
            size = "small" if abs(d) < .5 else ("medium" if abs(d) < .8 else "large")
            st.caption(f"Cohen's d = **{d:.3f}** → a **{size}** effect size.")
            (st.success if p < alpha else st.warning)(verdict(p, alpha))
            fig, ax = plt.subplots(figsize=(8, 4))
            sns.boxplot(data=df, x=grp, y=sub, hue=grp, legend=False, ax=ax)
            st.pyplot(fig)

    # ---- paired ----
    elif test == "Paired t-Test":
        c = st.columns(2)
        a_ = c[0].selectbox("Variable 1", SUBJECTS, index=0, key="tp_a")
        b_ = c[1].selectbox("Variable 2", SUBJECTS, index=1, key="tp_b")
        if a_ == b_:
            st.error("Choose two different variables.")
        else:
            st.markdown("**H₀:** mean difference = 0   |   **H₁:** mean difference ≠ 0")
            t, p = stats.ttest_rel(df[a_], df[b_])
            diff = df[a_] - df[b_]
            m = st.columns(4)
            m[0].metric(f"Mean {a_}", f"{df[a_].mean():.2f}")
            m[1].metric(f"Mean {b_}", f"{df[b_].mean():.2f}")
            m[2].metric("Mean difference", f"{diff.mean():+.2f}")
            m[3].metric("p-value", f"{p:.3e}")
            st.caption(f"t = {t:.4f}, df = {len(df)-1}, SD of differences = {diff.std(ddof=1):.2f}")
            (st.success if p < alpha else st.warning)(verdict(p, alpha))
            fig, ax = plt.subplots(figsize=(8, 3.6))
            ax.hist(diff, bins=25, color="#4C72B0", edgecolor="white")
            ax.axvline(0, color="red", ls="--", label="no difference")
            ax.axvline(diff.mean(), color="black", ls="-", label=f"mean = {diff.mean():.2f}")
            ax.set_xlabel(f"{a_} − {b_}"); ax.legend()
            st.pyplot(fig)

    # ---- anova ----
    elif test == "One-Way ANOVA":
        c = st.columns(2)
        sub = c[0].selectbox("Variable", SUBJECTS, key="an_s")
        grp = c[1].selectbox("Grouping variable",
                             ["parental_level_of_education", "race_ethnicity",
                              "lunch", "gender"], key="an_g")
        groups, labels = [], []
        for lab, g in df.groupby(grp):
            if len(g) > 1:
                groups.append(g[sub].values); labels.append(lab)
        if len(groups) < 2:
            st.error("Need at least two groups.")
        else:
            st.markdown(f"**H₀:** all {len(groups)} group means are equal   |   "
                        f"**H₁:** at least one differs")
            f, p = stats.f_oneway(*groups)
            m = st.columns(4)
            m[0].metric("F-statistic", f"{f:.4f}")
            m[1].metric("df between", len(groups) - 1)
            m[2].metric("df within", len(df) - len(groups))
            m[3].metric("p-value", f"{p:.3e}")
            (st.success if p < alpha else st.warning)(verdict(p, alpha))
            st.dataframe(df.groupby(grp)[sub].agg(["count", "mean", "std"]).round(2),
                         use_container_width=True)
            if p < alpha:
                st.markdown("**Tukey HSD post-hoc test** — which pairs actually differ:")
                try:
                    from statsmodels.stats.multicomp import pairwise_tukeyhsd
                    tk = pairwise_tukeyhsd(df[sub], df[grp], alpha=alpha)
                    st.dataframe(pd.DataFrame(tk.summary().data[1:],
                                              columns=tk.summary().data[0]),
                                 use_container_width=True)
                except ImportError:
                    st.caption("Install `statsmodels` to see the post-hoc test.")
            fig, ax = plt.subplots(figsize=(9, 4.4))
            sns.boxplot(data=df, x=grp, y=sub, hue=grp, legend=False, ax=ax)
            plt.xticks(rotation=20)
            st.pyplot(fig)

    # ---- chi square ----
    elif test == "Chi-Square Test of Independence":
        c = st.columns(2)
        v1 = c[0].selectbox("Variable 1", ["gender", "lunch", "test_preparation_course",
                                           "parental_level_of_education",
                                           "race_ethnicity"], key="x_a")
        v2 = c[1].selectbox("Variable 2", ["passed_math", "gender", "lunch",
                                           "test_preparation_course"], index=0, key="x_b")
        if v1 == v2:
            st.error("Choose two different variables.")
        else:
            ct = pd.crosstab(df[v1], df[v2])
            st.markdown(f"**H₀:** `{v1}` and `{v2}` are independent   |   "
                        f"**H₁:** they are associated")
            st.markdown("**Observed frequencies**")
            st.dataframe(ct, use_container_width=True)
            chi2, p, dof, exp = stats.chi2_contingency(ct)
            st.markdown("**Expected frequencies (under H₀)**")
            st.dataframe(pd.DataFrame(exp.round(2), index=ct.index, columns=ct.columns),
                         use_container_width=True)
            n_ = ct.values.sum()
            cv = np.sqrt(chi2 / (n_ * (min(ct.shape) - 1)))
            m = st.columns(4)
            m[0].metric("χ²", f"{chi2:.4f}")
            m[1].metric("df", dof)
            m[2].metric("p-value", f"{p:.3e}")
            m[3].metric("Cramér's V", f"{cv:.4f}")
            if (exp < 5).any():
                st.warning("Some expected frequencies are below 5 — the chi-square "
                           "approximation may be unreliable here.")
            (st.success if p < alpha else st.warning)(verdict(p, alpha))

    # ---- correlation ----
    elif test == "Correlation (Pearson & Spearman)":
        c = st.columns(2)
        a_ = c[0].selectbox("Variable 1", SUBJECTS, index=0, key="co_a")
        b_ = c[1].selectbox("Variable 2", SUBJECTS, index=1, key="co_b")
        if a_ == b_:
            st.error("Choose two different variables.")
        else:
            st.markdown("**H₀:** the correlation is 0   |   **H₁:** the correlation is not 0")
            r, pr = stats.pearsonr(df[a_], df[b_])
            rho, ps = stats.spearmanr(df[a_], df[b_])
            m = st.columns(4)
            m[0].metric("Pearson r", f"{r:.4f}")
            m[1].metric("Pearson p", f"{pr:.2e}")
            m[2].metric("Spearman ρ", f"{rho:.4f}")
            m[3].metric("Spearman p", f"{ps:.2e}")
            strength = ("very strong" if abs(r) >= .8 else "strong" if abs(r) >= .6
                        else "moderate" if abs(r) >= .4 else "weak")
            st.info(f"r² = **{r**2:.4f}** → about **{r**2*100:.1f}%** of the variation in "
                    f"`{b_}` is explained by `{a_}`. This is a **{strength} "
                    f"{'positive' if r > 0 else 'negative'}** linear relationship.")
            (st.success if pr < alpha else st.warning)(verdict(pr, alpha))
            fig, ax = plt.subplots(figsize=(8, 5))
            sns.regplot(data=df, x=a_, y=b_, scatter_kws={"alpha": .5},
                        line_kws={"color": "black", "ls": "--"}, ax=ax)
            ax.set_title(f"{a_} vs {b_}  (r = {r:.3f})")
            st.pyplot(fig)

    # ---- CI ----
    else:
        c = st.columns(3)
        sub = c[0].selectbox("Variable", SUBJECTS, key="ci_s")
        conf = c[1].selectbox("Confidence level", [0.90, 0.95, 0.99], index=1)
        n_samp = c[2].number_input("Sample size (0 = use all rows)", 0, len(df), 0)

        data = df[sub] if n_samp == 0 else df[sub].sample(int(n_samp), random_state=42)
        n_ = len(data); mean_ = data.mean(); sd_ = data.std(ddof=1)
        se_ = sd_ / np.sqrt(n_)
        tc = stats.t.ppf(1 - (1 - conf) / 2, n_ - 1)
        lo_, hi_ = mean_ - tc * se_, mean_ + tc * se_

        st.latex(rf"\bar{{x}} \pm t_{{\alpha/2}} \cdot \frac{{s}}{{\sqrt{{n}}}} = "
                 rf"{mean_:.2f} \pm {tc:.3f} \times {se_:.4f}")
        m = st.columns(4)
        m[0].metric("n", n_)
        m[1].metric("Mean", f"{mean_:.4f}")
        m[2].metric("Std error", f"{se_:.4f}")
        m[3].metric("Margin of error", f"{tc*se_:.4f}")
        st.success(f"**{int(conf*100)}% confidence interval: [{lo_:.2f}, {hi_:.2f}]** — "
                   f"we are {int(conf*100)}% confident the true population mean "
                   f"{sub.replace('_score','')} score lies in this range.")

        fig, ax = plt.subplots(figsize=(8, 2.4))
        ax.errorbar(mean_, 0, xerr=tc * se_, fmt="o", color="#4C72B0",
                    capsize=8, markersize=10, lw=2)
        ax.axvline(lo_, color="gray", ls=":"); ax.axvline(hi_, color="gray", ls=":")
        ax.set_yticks([]); ax.set_xlabel(sub)
        ax.set_title(f"{int(conf*100)}% CI = [{lo_:.2f}, {hi_:.2f}]")
        st.pyplot(fig)
        st.caption("Note: a larger sample gives a narrower (more precise) interval. "
                   "Try changing the sample size above.")

st.markdown("---")
st.caption("Students Performance in Exams · Probability and Statistics group project · "
           "GUI v2.0 built with Streamlit")
