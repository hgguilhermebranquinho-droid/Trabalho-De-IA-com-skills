from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import FuncFormatter


BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "papelaria_limpa.csv"


def formatar_reais(valor: float) -> str:
    """Formata um número como moeda brasileira, sem depender da localidade do sistema."""
    return f"R$ {valor:,.2f}".replace(",", "~").replace(".", ",").replace("~", ".")


def criar_grafico(df: pd.DataFrame, coluna: str, titulo: str, eixo_x: str,
                  arquivo: str, cor: str) -> pd.Series:
    totais = df.groupby(coluna)["valor_venda"].sum().sort_values(ascending=False)

    fig, ax = plt.subplots(figsize=(9, 5.5))
    barras = ax.bar(totais.index.astype(str), totais.values, color=cor, width=0.65)

    ax.set_title(titulo, fontsize=15, pad=14)
    ax.set_xlabel(eixo_x)
    ax.set_ylabel("Valor total vendido (R$)")
    ax.yaxis.set_major_formatter(FuncFormatter(lambda valor, _: formatar_reais(valor)))
    ax.set_ylim(bottom=0, top=float(totais.max()) * 1.18)
    ax.bar_label(
        barras,
        labels=[formatar_reais(valor) for valor in totais.values],
        padding=4,
        fontsize=10,
    )
    ax.grid(axis="y", alpha=0.25)
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    fig.tight_layout()
    caminho = BASE_DIR / arquivo
    fig.savefig(caminho, dpi=160, bbox_inches="tight")
    plt.close(fig)
    print(f"Salvo: {caminho}")
    return totais


def main() -> None:
    df = pd.read_csv(CSV_PATH, encoding="utf-8-sig")
    required = {"categoria", "cidade", "valor_venda"}
    missing = required.difference(df.columns)
    if missing:
        raise ValueError(f"Colunas ausentes no CSV: {', '.join(sorted(missing))}")

    df["valor_venda"] = pd.to_numeric(df["valor_venda"], errors="raise")

    por_categoria = criar_grafico(
        df,
        coluna="categoria",
        titulo="Valor total vendido por categoria",
        eixo_x="Categoria",
        arquivo="categorias.png",
        cor="#4C78A8",
    )
    por_cidade = criar_grafico(
        df,
        coluna="cidade",
        titulo="Valor total vendido por cidade",
        eixo_x="Cidade",
        arquivo="cidades.png",
        cor="#F58518",
    )

    print("Totais por categoria:")
    print(por_categoria.to_string())
    print("Totais por cidade:")
    print(por_cidade.to_string())


if __name__ == "__main__":
    main()
