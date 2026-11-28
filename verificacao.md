# Verificação da análise da papelaria

## Escopo e método

- Li `vendas_papelaria.csv`, `papelaria_limpa.csv`, `resumo.md` e `graficos.py` localmente.
- Fiz os recálculos com `C:/Users/Dados_GB/Documents/Multiagentes/multiagentes/.venv/Scripts/python.exe` e pandas 3.1.1. Não usei integrações nem dados externos.
- A skill `validate-data` não está disponível nos diretórios de skills encontrados; a conferência abaixo foi feita diretamente nos arquivos.

## Linhas, vendas e valor

- O original tem **182 linhas e 8 colunas**. Ao remover somente as **2 linhas excedentes de duplicatas exatas**, restam **180 linhas**.
- Os IDs repetidos são `V0010` e `V0020`; cada um identifica duas cópias da mesma linha. A cópia limpa tem **180 linhas e 180 IDs distintos**.
- Como cada linha representa uma venda, a quantidade de vendas na cópia limpa é **180**. A soma da coluna `quantidade` é **548 unidades**.
- Recalculei `quantidade × preco_unitario` no original após deduplicar: **R$ 20.059,00**. Recalculei também na cópia limpa e somei a coluna `valor_venda`: ambos deram **R$ 20.059,00**.
- As **180** linhas limpas têm `valor_venda` igual ao produto de `quantidade` por `preco_unitario`. Incluindo no total as duas linhas repetidas do original, o resultado seria **R$ 20.066,00**; por isso, o total do resumo usa corretamente a cópia deduplicada.

## Subtotais e conclusões

- Total recalculado por categoria: `Acessórios` **R$ 10.517,00**, `Livros` **R$ 7.438,00** e `Papelaria` **R$ 2.104,00**. A soma é **R$ 20.059,00**, igual ao total geral.
- Total recalculado por cidade: Campinas **R$ 8.578,00**, Santos **R$ 6.937,50** e Sorocaba **R$ 4.543,50**. A soma também é **R$ 20.059,00**.
- Conferi ainda a mediana (**R$ 84,00**), os extremos (**R$ 3,50** e **R$ 475,00**), os 90 dias no intervalo de `2026-01-01` a `2026-03-31`, as contagens por categoria/cidade/pagamento e os tratamentos descritos no resumo; esses resultados conferem com os arquivos.
- Ajustei em `resumo.md` a formatação do total para incluir o separador de milhar (`R$ 20.059,00`). Não encontrei discrepância numérica nas conclusões.

## Código dos gráficos

- `graficos.py` define a entrada como `BASE_DIR / "papelaria_limpa.csv"` e passa esse caminho a `pd.read_csv`; portanto, usa a base limpa correta.
- O código soma `valor_venda` por `categoria` e por `cidade`. Os subtotais correspondem aos recálculos acima. A sintaxe do arquivo foi analisada com `ast.parse`.
- Os valores representam vendas calculadas; não são lucro.
