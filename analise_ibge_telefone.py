"""
Anhembi Morumbi 2022 A3 - IBGE (Censo 2010)
Domicilios particulares permanentes, por existencia de telefone.

Reproduz, em Python, a analise ensinada no video:
https://youtu.be/6ZSTQOBPOhQ

- leitura da planilha do IBGE com pandas (Excel ou CSV);
- tratamento dos dados (sem celulas em branco) e groupby;
- mapa de calor, grafico de colunas, boxplot e regressao linear;
- tabela de medias por regiao (base do grafico de radar feito no Excel).

Uso:
    python analise_ibge_telefone.py caminho/para/planilha_ibge.xlsx

No Google Colab, faca upload da planilha ou monte o Google Drive
(como no video) e ajuste o caminho.

Nenhum dado e inventado: o script le a planilha fornecida pelo usuario.
"""

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.linear_model import LinearRegression

# Categorias analisadas no trabalho (nomes procurados nas colunas da planilha)
CATEGORIAS = {
    "so_fixo": ["so fixo", "somente fixo", "apenas fixo", "fixo"],
    "so_celular": ["so celular", "somente celular", "apenas celular", "celular"],
    "fixo_e_celular": ["fixo e celular", "ambos", "fixo/celular"],
    "sem_telefone": ["sem telefone", "nenhum", "sem nenhum"],
}
COLUNAS_LOCAL = ["regiao", "região", "uf", "unidade da federacao",
                 "unidade da federação", "estado", "local"]


def normalizar(texto: str) -> str:
    return str(texto).strip().lower()


def ler_planilha(caminho: Path) -> pd.DataFrame:
    if caminho.suffix.lower() in {".xlsx", ".xls"}:
        return pd.read_excel(caminho)
    if caminho.suffix.lower() == ".csv":
        return pd.read_csv(caminho, sep=None, engine="python")
    raise ValueError("Formato nao suportado: use .xlsx, .xls ou .csv")


def identificar_colunas(df: pd.DataFrame) -> tuple[str, dict[str, str]]:
    colunas = {normalizar(c): c for c in df.columns}

    local = next((colunas[c] for c in COLUNAS_LOCAL if c in colunas), None)
    if local is None:
        raise ValueError(
            f"Coluna de regiao/UF nao encontrada. Colunas da planilha: {list(df.columns)}"
        )

    encontradas: dict[str, str] = {}
    for categoria, apelidos in CATEGORIAS.items():
        for apelido in apelidos:
            # evita que "fixo" case com a coluna "fixo e celular"
            candidatos = [
                original for norm, original in colunas.items()
                if apelido in norm and original not in encontradas.values()
                and not (categoria == "so_fixo" and "celular" in norm)
                and not (categoria == "so_celular" and "fixo" in norm)
            ]
            if candidatos:
                encontradas[categoria] = candidatos[0]
                break

    faltando = set(CATEGORIAS) - set(encontradas)
    if faltando:
        raise ValueError(
            f"Categorias nao encontradas na planilha: {sorted(faltando)}. "
            f"Colunas disponiveis: {list(df.columns)}"
        )
    return local, encontradas


def main() -> None:
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    caminho = Path(sys.argv[1])
    df = ler_planilha(caminho)
    local, categorias = identificar_colunas(df)

    # Tratamento: numeros de verdade, sem celulas em branco
    dados = df[[local, *categorias.values()]].copy()
    dados.columns = ["local", *categorias.keys()]
    for coluna in categorias:
        dados[coluna] = pd.to_numeric(dados[coluna], errors="coerce")
    dados = dados.dropna().reset_index(drop=True)
    print(f"Linhas validas apos tratamento: {len(dados)}")
    print(dados.head())

    saida = Path("graficos")
    saida.mkdir(exist_ok=True)
    colunas = list(categorias.keys())

    # Medias por local (groupby) - base da comparacao e do grafico de radar
    medias = dados.groupby("local")[colunas].mean()
    print("\nMedias por local:")
    print(medias)
    medias.to_csv(saida / "medias_por_local.csv")

    # Mapa de calor
    plt.figure(figsize=(10, 6))
    sns.heatmap(medias, annot=True, fmt=".0f", cmap="YlGnBu")
    plt.title("Domicilios por existencia de telefone - medias por local")
    plt.tight_layout()
    plt.savefig(saida / "mapa_de_calor.png", dpi=150)
    plt.close()

    # Grafico de colunas
    medias.plot(kind="bar", figsize=(12, 6))
    plt.title("Telefone fixo x celular nos domicilios (Censo 2010)")
    plt.ylabel("Domicilios")
    plt.tight_layout()
    plt.savefig(saida / "grafico_colunas.png", dpi=150)
    plt.close()

    # Boxplot
    plt.figure(figsize=(10, 6))
    sns.boxplot(data=dados[colunas])
    plt.title("Distribuicao das categorias de telefone")
    plt.tight_layout()
    plt.savefig(saida / "boxplot.png", dpi=150)
    plt.close()

    # Regressao linear: so celular x fixo e celular
    x = dados[["so_celular"]].values
    y = dados["fixo_e_celular"].values
    modelo = LinearRegression().fit(x, y)
    print(f"\nRegressao linear (so celular -> fixo e celular): "
          f"coef={modelo.coef_[0]:.4f}, intercepto={modelo.intercept_:.2f}, "
          f"R2={modelo.score(x, y):.4f}")

    plt.figure(figsize=(8, 6))
    plt.scatter(x, y, alpha=0.7)
    xs = np.linspace(x.min(), x.max(), 100).reshape(-1, 1)
    plt.plot(xs, modelo.predict(xs), color="red")
    plt.xlabel("So celular")
    plt.ylabel("Fixo e celular")
    plt.title("Regressao linear")
    plt.tight_layout()
    plt.savefig(saida / "regressao_linear.png", dpi=150)
    plt.close()

    print(f"\nGraficos salvos em {saida}/")


if __name__ == "__main__":
    main()
