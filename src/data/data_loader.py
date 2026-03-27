import pandas as pd
from config import DATA_PATH

def load():
    return pd.read_csv(DATA_PATH)
