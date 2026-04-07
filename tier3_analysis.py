import pandas as pd
import numpy as np

# Load data
df = pd.read_csv("data/student_performance.csv")

# =========================
# Bootstrap Function
# =========================
def bootstrap_ci(data, n_bootstrap=10000):
    means = []

    for _ in range(n_bootstrap):
        sample = np.random.choice(data, size=len(data), replace=True)
        means.append(np.mean(sample))

    lower = np.percentile(means, 2.5)
    upper = np.percentile(means, 97.5)

    return lower, upper


# =========================
# Apply Bootstrap
# =========================
intern_yes = df[df["has_internship"] == "Yes"]["gpa"].dropna()
intern_no = df[df["has_internship"] == "No"]["gpa"].dropna()

ci_yes = bootstrap_ci(intern_yes)
ci_no = bootstrap_ci(intern_no)

print("=== Tier 3: Bootstrap Confidence Intervals ===")
print(f"Internship GPA 95% CI: ({ci_yes[0]:.4f}, {ci_yes[1]:.4f})")
print(f"No Internship GPA 95% CI: ({ci_no[0]:.4f}, {ci_no[1]:.4f})")

# =========================
# Power Analysis
# =========================

from statsmodels.stats.power import TTestIndPower

analysis = TTestIndPower()

# Use your observed effect size from Task 4
effect_size = 0.7061

sample_size = analysis.solve_power(
    effect_size=effect_size,
    power=0.8,
    alpha=0.05,
    ratio=1
)

print("\n=== Power Analysis ===")
print(f"Required sample size per group: {sample_size:.2f}")

# =========================
# Simulation: False Positive Rate
# =========================

from scipy.stats import ttest_ind

def simulate_false_positive(n_simulations=1000):
    false_positives = 0

    for _ in range(n_simulations):
        # Generate data with NO real difference
        group1 = np.random.normal(loc=3.0, scale=0.5, size=50)
        group2 = np.random.normal(loc=3.0, scale=0.5, size=50)

        _, p = ttest_ind(group1, group2)

        if p < 0.05:
            false_positives += 1

    return false_positives / n_simulations


fp_rate = simulate_false_positive()

print("\n=== Simulation: False Positive Rate ===")
print(f"False positive rate: {fp_rate:.4f}")