import pandas as pd
from eda_report import generate_eda_report
import os

def test_small_dataframe():
    df = pd.DataFrame({
        "a": [1, 2, 3],
        "b": [4, 5, 6]
    })

    generate_eda_report(df, output_dir="test_output")
    assert os.path.exists("test_output/data_profile.txt")


def test_missing_values():
    df = pd.DataFrame({
        "a": [1, None, 3],
        "b": [None, 5, 6]
    })

    generate_eda_report(df, output_dir="test_output2")
    assert os.path.exists("test_output2/missing_data.png")


def test_mixed_types():
    df = pd.DataFrame({
        "num": [1, 2, 3],
        "cat": ["a", "b", "c"]
    })

    generate_eda_report(df, output_dir="test_output3")
    assert os.path.exists("test_output3/data_profile.txt")