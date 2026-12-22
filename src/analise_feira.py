import pandas as pd

arquivo = "data/raw/CAGEDMOV202601.txt"
MUNICIPIO_FEIRA = "291080"

colunas = ["município", "seção", "saldomovimentação"]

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

print("Valores encontrados no saldo:")
print(df["saldomovimentação"].value_counts())

df["admissão"] = df["saldomovimentação"] == 1
df["desligamento"] = df["saldomovimentação"] == -1

resumo = (
    df.groupby("seção")
    .agg(
        admissões=("admissão", "sum"),
        desligamentos=("desligamento", "sum"),
        saldo=("saldomovimentação", "sum"),
    )
    .sort_values("saldo", ascending=False)
)

print(f"\nMovimentações em Feira de Santana: {len(df)}")
print(resumo)