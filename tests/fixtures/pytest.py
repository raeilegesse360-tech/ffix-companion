import pandas as pd
from pathlib import Path
import logging
import pytest

def load_actions_csv(path: str | Path) -> pd.dataframe:
    df = pd.read_csv(path,sep=";")
    