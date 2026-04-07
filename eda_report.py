import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import os
import shutil

# Set plot style
sns.set(style="whitegrid")

def generate_eda_report(df, output_dir="output", columns=None):
    
    # Remove existing output directory to avoid duplicate files
    if os.path.exists(output_dir):
        shutil.rmtree(output_dir)

    # Create fresh output directory
    os.makedirs(output_dir, exist_ok=True)

    # Optional column selection
    if columns:
        df = df[columns]

    # ---------------- Data Profile ----------------
    with open(f"{output_dir}/data_profile.txt", "w") as f:
        f.write("=== DATA PROFILE ===\n\n")
        f.write(f"Shape: {df.shape}\n\n")

        f.write("=== DATA TYPES ===\n")
        for col in df.columns:
            f.write(f"{col}: {df[col].dtype}\n")

        f.write("\n=== MISSING VALUES ===\n")
        missing = df.isnull().sum()
        for col in df.columns:
            pct = (missing[col] / len(df)) * 100
            f.write(f"{col}: {missing[col]} ({pct:.2f}%)\n")

    # ---------------- Numeric Columns ----------------
    numeric_cols = df.select_dtypes(include=np.number).columns

    # ---------------- Distribution Plots ----------------
    for col in numeric_cols:
        sns.histplot(df[col].dropna(), kde=True)
        plt.title(f"{col} Distribution")
        plt.savefig(f"{output_dir}/{col}_distribution.png")
        plt.clf()

    # ---------------- Correlation ----------------
    if len(numeric_cols) > 1:
        corr = df[numeric_cols].corr()

        sns.heatmap(corr, annot=True, cmap="coolwarm")
        plt.title("Correlation Heatmap")
        plt.savefig(f"{output_dir}/correlation_heatmap.png")
        plt.clf()

    # ---------------- Missing Data Visualization ----------------
    sns.heatmap(df.isnull(), cbar=False)
    plt.title("Missing Data Heatmap")
    plt.savefig(f"{output_dir}/missing_data.png")
    plt.clf()

    # ---------------- Outliers (IQR Method) ----------------
    with open(f"{output_dir}/outliers.txt", "w") as f:
        f.write("=== OUTLIER SUMMARY (IQR METHOD) ===\n\n")

        for col in numeric_cols:
            Q1 = df[col].quantile(0.25)
            Q3 = df[col].quantile(0.75)
            IQR = Q3 - Q1

            lower = Q1 - 1.5 * IQR
            upper = Q3 + 1.5 * IQR

            outliers = df[(df[col] < lower) | (df[col] > upper)]

            f.write(f"{col}: {len(outliers)} outliers\n")

    print(f"EDA report generated in '{output_dir}'")