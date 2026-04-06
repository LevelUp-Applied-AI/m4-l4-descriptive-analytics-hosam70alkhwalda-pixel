"""Lab 4 — Descriptive Analytics: Student Performance EDA

Conduct exploratory data analysis on the student performance dataset.
Produce distribution plots, correlation analysis, hypothesis tests,
and a written findings report.

Usage:
    python eda_analysis.py
"""
import os
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from scipy.stats import ttest_ind, chi2_contingency


def load_and_profile(filepath):
    """Load the dataset and generate a data profile report."""
    
    os.makedirs("output", exist_ok=True)

    # Load dataset
    df = pd.read_csv(filepath)

    # Basic info
    shape = df.shape
    df.info()
    describe = df.describe()

    # Missing values
    missing = df.isnull().sum()
    missing_pct = (missing / len(df)) * 100

    # Save profile
    with open("output/data_profile.txt", "w") as f:
        f.write("=== DATA PROFILE ===\n\n")
        
        f.write(f"Shape: {shape}\n\n")
        
        f.write("=== DATA TYPES ===\n")
        for col in df.columns:
            f.write(f"{col}: {df[col].dtype}\n")
        
        f.write("\n=== MISSING VALUES ===\n")
        for col in df.columns:
            f.write(f"{col}: {missing[col]} ({missing_pct[col]:.2f}%)\n")
        
        f.write("\n=== CLEANING DECISIONS ===\n")
        f.write("- commute_minutes: filled with median\n")
        f.write("- study_hours_weekly: rows dropped\n")

    # Cleaning
    df["commute_minutes"].fillna(df["commute_minutes"].median(), inplace=True)
    df = df.dropna(subset=["study_hours_weekly"])

    print("Data profile saved to output/data_profile.txt")

    return df


def plot_distributions(df):
    """Create distribution plots for key numeric variables."""

    sns.histplot(df["gpa"], kde=True)
    plt.savefig("output/gpa_distribution.png")
    plt.clf()

    sns.histplot(df["study_hours_weekly"], kde=True)
    plt.savefig("output/study_hours_distribution.png")
    plt.clf()

    sns.histplot(df["attendance_pct"], kde=True)
    plt.savefig("output/attendance_distribution.png")
    plt.clf()

    sns.boxplot(x="department", y="gpa", data=df)
    plt.xticks(rotation=45)
    plt.savefig("output/gpa_by_department.png")
    plt.clf()

    sns.countplot(x="scholarship", data=df)
    plt.xticks(rotation=45)
    plt.savefig("output/scholarship_distribution.png")
    plt.clf()


def plot_correlations(df):
    """Analyze and visualize relationships between numeric variables."""

    corr_matrix = df.corr(numeric_only=True)

    plt.figure(figsize=(8,6))
    sns.heatmap(corr_matrix, annot=True, cmap='coolwarm')
    plt.title("Correlation Heatmap")
    plt.savefig("output/correlation_heatmap.png")
    plt.clf()

    corr_pairs = corr_matrix.unstack()
    corr_pairs = corr_pairs[corr_pairs < 1]
    top_pairs = corr_pairs.abs().sort_values(ascending=False)

    used = set()
    top_two = []

    for (var1, var2), value in top_pairs.items():
        if (var2, var1) not in used:
            top_two.append((var1, var2))
            used.add((var1, var2))
        if len(top_two) == 2:
            break

    for i, (x, y) in enumerate(top_two):
        sns.scatterplot(x=df[x], y=df[y])
        plt.title(f"{x} vs {y}")
        plt.savefig(f"output/scatter_{i+1}_{x}_vs_{y}.png")
        plt.clf()

    print("Correlation analysis completed")


def run_hypothesis_tests(df):
    """Run statistical tests to validate observed patterns."""

    # Hypothesis 1
    intern_yes = df[df["has_internship"] == "Yes"]["gpa"]
    intern_no = df[df["has_internship"] == "No"]["gpa"]

    t_stat, p_value = ttest_ind(intern_yes, intern_no)

    mean_diff = intern_yes.mean() - intern_no.mean()
    pooled_std = np.sqrt((intern_yes.std()**2 + intern_no.std()**2) / 2)
    cohen_d = mean_diff / pooled_std

    print("\n=== Hypothesis 1: Internship vs GPA ===")
    print(f"T-statistic: {t_stat:.4f}")
    print(f"P-value: {p_value:.4f}")
    print(f"Cohen's d: {cohen_d:.4f}")

    if p_value < 0.05:
        print("Significant difference")
    else:
        print("No significant difference")

    # Hypothesis 2
    contingency_table = pd.crosstab(df["department"], df["scholarship"])

    chi2, p, dof, expected = chi2_contingency(contingency_table)

    print("\n=== Hypothesis 2: Scholarship vs Department ===")
    print(f"Chi-square: {chi2:.4f}")
    print(f"P-value: {p:.4f}")

    if p < 0.05:
        print("Significant association")
    else:
        print("No significant association")


def main():
    """Orchestrate the full EDA pipeline."""

    os.makedirs("output", exist_ok=True)

    df = load_and_profile("data/student_performance.csv")

    plot_distributions(df)
    plot_correlations(df)
    run_hypothesis_tests(df)


if __name__ == "__main__":
    main()
