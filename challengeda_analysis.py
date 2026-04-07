# challengeda_analysis.py

import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import os

from scipy.stats import f_oneway, ttest_ind
from itertools import combinations

# ---------------- Setup Paths ----------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "data", "student_performance.csv")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

os.makedirs(OUTPUT_DIR, exist_ok=True)

# ---------------- Load Data ----------------

df = pd.read_csv(DATA_PATH)

# ---------------- Basic Info ----------------

shape = df.shape
missing = df.isnull().sum()
missing_pct = (missing / len(df)) * 100

profile_path = os.path.join(OUTPUT_DIR, "data_profile.txt")
with open(profile_path, "w") as f:
    f.write(f"Shape: {shape}\n\n")
    f.write("Missing Values:\n")
    for col in df.columns:
        f.write(f"{col}: {missing[col]} ({missing_pct[col]:.2f}%)\n")

# ---------------- Cleaning ----------------

df["commute_minutes"] = df["commute_minutes"].fillna(df["commute_minutes"].median())
df = df.dropna(subset=["study_hours_weekly"])

# ---------------- Visualizations ----------------

sns.histplot(df["gpa"], kde=True)
plt.savefig(os.path.join(OUTPUT_DIR, "gpa_distribution.png"))
plt.clf()

sns.histplot(df["study_hours_weekly"], kde=True)
plt.savefig(os.path.join(OUTPUT_DIR, "study_hours_distribution.png"))
plt.clf()

sns.histplot(df["attendance_pct"], kde=True)
plt.savefig(os.path.join(OUTPUT_DIR, "attendance_distribution.png"))
plt.clf()

sns.boxplot(x="department", y="gpa", data=df)
plt.xticks(rotation=45)
plt.savefig(os.path.join(OUTPUT_DIR, "gpa_by_department.png"))
plt.clf()

sns.countplot(x="scholarship", data=df)
plt.xticks(rotation=45)
plt.savefig(os.path.join(OUTPUT_DIR, "scholarship_distribution.png"))
plt.clf()

# ---------------- Correlation Analysis ----------------

corr_matrix = df.corr(numeric_only=True)

plt.figure(figsize=(8,6))
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm')
plt.title("Correlation Heatmap")
plt.savefig(os.path.join(OUTPUT_DIR, "correlation_heatmap.png"))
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
    plt.savefig(os.path.join(OUTPUT_DIR, f"scatter_{i+1}_{x}_vs_{y}.png"))
    plt.clf()

# ---------------- ANOVA ----------------

groups = df.groupby("department")["gpa"].apply(list)
f_stat, p_value = f_oneway(*groups)

print("=== ANOVA: GPA across Departments ===")
print(f"F-statistic: {f_stat:.4f}")
print(f"P-value: {p_value:.4f}")

# ---------------- Post-hoc (Bonferroni) ----------------

departments = df["department"].unique()
pairs = list(combinations(departments, 2))

alpha = 0.05 / len(pairs)

print("\n=== Post-hoc Tests (Bonferroni) ===")

for d1, d2 in pairs:
    group1 = df[df["department"] == d1]["gpa"]
    group2 = df[df["department"] == d2]["gpa"]

    t_stat, p = ttest_ind(group1, group2)

    if p < alpha:
        print(f"{d1} vs {d2}: Significant (p={p:.4f})")

# ---------------- Violin Plot ----------------

plt.figure(figsize=(8,6))
sns.violinplot(x="department", y="gpa", data=df)

plt.title("GPA Distribution by Department (Violin Plot)")
plt.xticks(rotation=45)

plt.savefig(os.path.join(OUTPUT_DIR, "gpa_violinplot.png"))
plt.clf()

print("\nAnalysis completed successfully ")