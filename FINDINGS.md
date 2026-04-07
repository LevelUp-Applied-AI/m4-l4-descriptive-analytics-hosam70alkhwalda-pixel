#  Descriptive Analytics Findings Report

## 1. Dataset Overview

The dataset contains 2,000 student records from Hashemite Technical University.
It includes the following variables:

* student_id
* department
* semester
* course_load
* study_hours_weekly
* gpa
* attendance_pct
* has_internship
* commute_minutes
* scholarship

### Data Quality Issues

* `commute_minutes` had missing values (~9%) → filled using median
* `study_hours_weekly` had no missing values after inspection
* `scholarship` contains missing values (~20%), kept as-is for analysis
* No major structural issues in the dataset

---

## 2. Distribution Analysis

* GPA distribution is **left-skewed**, with most students between 2.5 and 3.5
* Study hours follow a roughly **normal distribution**
* Attendance percentage is skewed toward higher values

### Department Differences

* Boxplot analysis shows variation in GPA across departments
* Some departments show slightly higher median GPA than others

 See:

* output/gpa_distribution.png
* output/gpa_by_department.png

---

## 3. Correlation Analysis

* A **moderate positive correlation** exists between `study_hours_weekly` and `gpa`
* `attendance_pct` also shows a positive relationship with GPA

### Interpretation

Students who study more and attend classes regularly tend to achieve better academic performance.

 Note: Correlation does not imply causation.

 See:

* output/correlation_heatmap.png
* output/scatter_1_*.png

---

## 4. Hypothesis Testing

### Hypothesis 1: Internship vs GPA

An independent samples t-test was conducted to compare GPA between students with and without internships.

* T-statistic: 13.5644
* P-value: 0.0000

### Interpretation:

The result is statistically significant (p < 0.05), indicating that students with internships have higher GPAs.

* Cohen’s d: 0.7061 → moderate to large effect size

---

### Hypothesis 2: Scholarship vs Department

A chi-square test was used to examine the relationship between scholarship type and department.

* Chi-square: 13.9486
* P-value: 0.3040

### Interpretation:

The result is not statistically significant (p > 0.05), indicating no strong association between scholarship type and department.

---

## 5. Recommendations

### 1. Expand Internship Opportunities

Students with internships have significantly higher GPAs, with a moderate-to-large effect size.
→ The university should increase internship programs and encourage student participation.

---

### 2. Promote Effective Study Habits

There is a clear positive relationship between study hours and GPA.
→ The university can provide study workshops and academic support programs.

---

### 3. Improve Student Attendance

Attendance is positively correlated with academic performance.
→ Implement policies or incentives to improve class attendance.

---

##  Conclusion

The analysis shows that academic performance is strongly influenced by study habits, attendance, and internship experience.
Encouraging these factors can lead to improved student outcomes at the university.
