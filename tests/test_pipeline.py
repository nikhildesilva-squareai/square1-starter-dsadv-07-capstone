"""Contract tests for the capstone pipeline."""

import pandas as pd
import pytest

from src.data import load_data
from src.analysis import run_analysis
from src.visualize import create_report


def test_load_data_returns_dataframe():
    result = load_data("data/sample.csv")
    assert isinstance(result, pd.DataFrame)


def test_run_analysis_returns_dict():
    df = pd.DataFrame({"a": [1, 2, 3]})
    result = run_analysis(df)
    assert isinstance(result, dict)


def test_create_report_not_empty():
    results = {"metric": 0.95}
    report = create_report(results)
    assert report is not None and len(report) > 0
