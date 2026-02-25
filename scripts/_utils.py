"""Shared utilities for analysis scripts."""

import pandas as pd
from pathlib import Path
from collections import Counter

DELIMITER = ", "

def parse_multi_value(value, delimiter=DELIMITER):
    """Split a delimited string into a list of values."""
    if pd.isna(value) or str(value).strip() == "":
        return []
    return [v.strip() for v in str(value).split(delimiter)]

def count_multi_value_column(series, delimiter=DELIMITER):
    """Count occurrences in a column with delimited values."""
    counter = Counter()
    for value in series:
        counter.update(parse_multi_value(value, delimiter))
    return counter

def save_csv(df, path, msg=None):
    """Save dataframe to CSV and optionally print message."""
    df.to_csv(path, index=False)
    if msg:
        print(msg)
