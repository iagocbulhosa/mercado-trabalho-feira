import pandas as pd

arquivo = "data/raw/CAGEDMOV202601.txt"

df = pd.read_csv(arquivo, sep=";", nrows=5, dtype=str, encoding="utf-8")
print(df.columns.tolist())
print(df.head())