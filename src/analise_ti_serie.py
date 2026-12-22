import glob
import os
import pandas as pd

PASTA = "data/raw"
MUNICIPIO_FEIRA = "291080"
PREFIXOS_TI = ("2123", "2124", "3171")
colunas = ["município", "cbo2002ocupação", "saldomovimentação"]

resultados = []

for arquivo in sorted(glob.glob(f"{PASTA}/CAGEDMOV*.txt")):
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

    resultados.append({
        "mês": os.path.basename(arquivo)[8:14],
        "movimentações_ti": len(ti),
        "admissões": int((ti["saldomovimentação"] == 1).sum()),
        "desligamentos": int((ti["saldomovimentação"] == -1).sum()),
        "saldo": int(ti["saldomovimentação"].sum()),
    })
    print("Processado:", os.path.basename(arquivo))

tabela = pd.DataFrame(resultados)
print()
print(tabela.to_string(index=False))