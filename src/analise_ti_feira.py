import pandas as pd

arquivo = "data/raw/CAGEDMOV202601.txt"
MUNICIPIO_FEIRA = "291080"
PREFIXOS_TI = ("2123", "2124", "3171")

colunas = ["município", "cbo2002ocupação", "saldomovimentação"]

partes = []
for bloco in pd.read_csv(
    arquivo,
    sep=";",
    usecols=colunas,
    dtype=str,
    encoding="utf-8",
    chunksize=500_000,
):
    partes.append(bloco[bloco["município"] == MUNICIPIO_FEIRA])

df = pd.concat(partes, ignore_index=True)
df["saldomovimentação"] = df["saldomovimentação"].astype(int)

ti = df[df["cbo2002ocupação"].str.startswith(PREFIXOS_TI)]

print(f"Movimentações de TI em Feira de Santana: {len(ti)}")
print(f"Admissões: {(ti['saldomovimentação'] == 1).sum()}")
print(f"Desligamentos: {(ti['saldomovimentação'] == -1).sum()}")
print(f"Saldo: {ti['saldomovimentação'].sum()}")

print("\nPor família CBO:")
print(
    ti.groupby(ti["cbo2002ocupação"].str[:4])["saldomovimentação"]
    .agg(["count", "sum"])
    .rename(columns={"count": "movimentações", "sum": "saldo"})
)