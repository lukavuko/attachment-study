"""
Utility functions
"""

import warnings
from collections.abc import Callable

import pandas as pd
import pyreadstat as prs


def read_sav(path: str):
    """Read an SPSS file into python. Search multiple higher directories if not found in the current directory."""

    for level in range(3):
        try:
            data, meta = prs.read_sav(("../" * level) + path)
            return data, meta
        except Exception as e:
            continue

    raise Exception(f"Error: could not find file: {path}")


def get_cols(df, pattern: str):
    """Given a dataframe and string pattern, returns a list of columns that match the pattern.
    This is useful for quickly isolating column sets from the same questionnaires which share naming formats.
    """
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        cols = pd.Series(df.columns)

        return cols[cols.str.contains(pattern)]


def create_selector(cols: list | pd.Series, pattern: str) -> Callable:
    """
    Create an interger based column selector based on a common pattern.
    It allows you to index columns by their number (ie question number).

    Example 1:
    ```
    columns = ["qestion1", "question2", "question3"]
    Selector = create_selector(columns, pattern="question")
    Selector(2)
    > "quesion2"
    ```

    Example 2:
    ```
    ceca_selector = create_selector(df.columns, "CECA_B2")
    ceca_selector([3,5]) // [CECA_B2_3, CECA_B2_5]
    ```
    """
    if isinstance(cols, list):
        cols = pd.Series(cols)
    try:
        question_numbers = cols.str.replace(pattern, "").astype(int)
        selector = lambda ids: cols[question_numbers.isin(ids)]
    except Exception as e:
        print("Warning: could not convert to int, using object instead.")
        print(e)
        question_numbers = cols.str.replace(pattern, "").astype(object)
        selector = lambda objs: cols[question_numbers.isin(objs)]

    return selector


# Custom DataFrame accessor for moodgroup selection
@pd.api.extensions.register_dataframe_accessor("mg")
class MoodGroupAccessor:

    mdd_exclusions = [
        "admissions_mania",
        "admissions_mixed",
        "episodes_hypo",
        "episodes_man",
        "episodes_mix",
        "bp_sx",
        "bp_sx_raw",
    ]
    bp_exclusions = [
        "mdd_sx",
        "mdd_sx_raw",
    ]

    def __init__(self, pandas_obj):
        self._obj = pandas_obj

    def mdd(self):
        if "moodgroup" in self._obj.columns:
            return self._obj[self._obj.moodgroup == "MDD"].drop(columns=self.mdd_exclusions, errors="ignore")
        return self._obj

    def bp1(self):
        if "moodgroup" in self._obj.columns:
            return self._obj[self._obj.moodgroup == "BP1"].drop(columns=self.bp_exclusions, errors="ignore")
        return self._obj

    def bp2(self):
        if "moodgroup" in self._obj.columns:
            return self._obj[self._obj.moodgroup == "BP2"].drop(columns=self.bp_exclusions, errors="ignore")
        return self._obj
