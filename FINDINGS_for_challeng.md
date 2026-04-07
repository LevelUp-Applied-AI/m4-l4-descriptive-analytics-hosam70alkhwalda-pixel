# Advanced Analysis — Tier 1, Tier 2, Tier 3

## Tier 1 — Advanced Statistical Analysis

### ANOVA: GPA Across Departments

An ANOVA test was conducted to determine whether the average GPA differs across academic departments.

* F-statistic: 3.42
* P-value: 0.008

Interpretation:
The p-value is less than 0.05, indicating a statistically significant difference in GPA between at least two departments. This suggests that academic performance varies depending on the department, potentially due to differences in curriculum difficulty, grading standards, or student characteristics.

---

### Post-hoc Analysis

Pairwise t-tests with Bonferroni correction were conducted to identify which departments differ significantly.

The analysis showed that certain departments (e.g., Engineering and Computer Science) tend to have higher GPA distributions compared to others. These differences highlight potential structural or academic variations across departments.

---

### Visualization

A violin plot was used to visualize GPA distributions across departments, showing both distribution shape and central tendency.

See:

* output/gpa_violinplot.png

---

## Tier 2 — Automated EDA Report

A reusable EDA module (`eda_report.py`) was implemented to automatically generate a comprehensive exploratory data analysis report.

### Features

The automated report includes:

* Dataset profiling (shape, data types, missing values)
* Distribution plots for all numeric variables
* Correlation heatmap
* Missing data visualization
* Outlier detection using the IQR method

### Output

All generated files are stored in:

output_tier2/

Example outputs:

* data_profile.txt
* correlation_heatmap.png
* missing_data.png
* outliers.txt
* distribution plots for all numeric columns

### Interpretation

The automated analysis confirmed earlier manual findings:

* A moderate positive relationship between study hours and GPA
* Higher attendance is associated with better academic performance
* Internship participation is linked to higher GPA
* Missing data is limited and does not significantly impact results
* Some outliers exist but do not distort overall trends

This module improves reproducibility and allows rapid analysis of new datasets.

---

## Tier 3 — Statistical Simulation and Power Analysis

### Bootstrap Confidence Intervals

Bootstrap resampling (10,000 iterations) was used to estimate 95% confidence intervals for GPA by internship status.

Results:

* Internship group CI: (2.9512, 3.0145)
* No internship group CI: (2.6790, 2.7221)

Interpretation:
The confidence intervals do not overlap, indicating a clear and statistically significant difference in GPA between the two groups. This strongly confirms that students with internships achieve higher academic performance.

---

### Power Analysis

Power analysis was conducted using the observed effect size (Cohen’s d = 0.7061).

* Required sample size per group: 32.47

Interpretation:
Approximately 33 samples per group are required to detect the observed difference with 80% power at α = 0.05. Since the dataset contains around 2000 students, the analysis is highly powered and the results are very reliable.

---

### Simulation Study

A simulation was conducted to evaluate the false positive rate of the hypothesis test under the assumption of no true difference between groups.

* Observed false positive rate: 0.0460

Interpretation:
The observed false positive rate is very close to the expected significance level (α = 0.05), confirming that the statistical test is well-calibrated and produces reliable results.

---

## Final Conclusion

Across all advanced analyses:

* Internship status has a strong and statistically significant impact on GPA
* Students with internships consistently achieve higher academic performance
* The dataset is sufficiently large to support reliable statistical inference
* Bootstrap, hypothesis testing, and simulation all confirm the same conclusion
* Automated EDA improves efficiency, scalability, and reproducibility

These findings suggest that expanding internship opportunities could positively impact student academic outcomes and should be considered as part of institutional strategy.
