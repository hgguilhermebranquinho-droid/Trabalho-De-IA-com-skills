# Perfil e tratamento: vendas_papelaria.csv

## Estrutura do original

- Arquivo analisado localmente, sem uso de banco de dados. Uma linha representa uma venda; `id_venda` é o identificador informado.
- **182 linhas e 8 colunas** no CSV original. Após a limpeza: **180 linhas e 9 colunas**, com `valor_venda` acrescentada.
- `id_venda` tem 180 valores distintos no original; dois IDs aparecem duas vezes (`V0010` e `V0020`). Em cada caso, as linhas repetidas são cópias exatas.
- Datas válidas: 182/182; intervalo de 2026-01-01 a 2026-03-31.

## Perfil por coluna

| Coluna | Tipo inferido | Distintos no original | Vazios no original |
|---|---|---:|---:|
| `id_venda` | identificador | 180 | 0 |
| `data` | data (ISO) | 90 | 0 |
| `cidade` | categoria | 6 | 0 |
| `categoria` | categoria | 4 | 0 |
| `produto` | categoria | 6 | 0 |
| `quantidade` | inteiro | 5 | 0 |
| `preco_unitario` | decimal | 6 | 0 |
| `forma_pagamento` | categoria | 4 | 4 |

## Problemas encontrados

- **Duplicatas:** 2 linhas excedentes, em dois grupos de duplicatas exatas. Os IDs envolvidos não tinham divergência entre seus registros; removida apenas a ocorrência repetida integralmente.
- **Cidade:** 6 valores com espaço no início/fim (duas ocorrências em cada uma de Campinas, Santos e Sorocaba).
- **Categoria:** 3 registros usam `acessórios` em minúsculas, em vez de `Acessórios`.
- **Pagamento:** 4 campos vazios (2,2% das linhas originais).
- Não há outros campos vazios; quantidades e preços são válidos e positivos. Não foram encontrados valores fora das três categorias esperadas.

## Tratamento aplicado

- O original `vendas_papelaria.csv` foi mantido intacto.
- Removidas 2 linhas de duplicatas exatas, mantendo a primeira ocorrência de cada venda.
- Removidos espaços no início/fim de `cidade`.
- Padronizada a grafia das categorias para `Livros`, `Papelaria` e `Acessórios`.
- Pagamentos vazios preenchidos com `Não informado`.
- Calculado `valor_venda` como `quantidade × preco_unitario`, usando decimal e gravando duas casas decimais.
- Cópia de trabalho salva em `papelaria_limpa.csv` (UTF-8 com BOM para compatibilidade com planilhas).

## Resumo dos valores calculados

- Vendas após remoção das duplicatas: **180**.
- Total de `valor_venda`: **R$ 20.059,00**; mediana por venda: **R$ 84,00**.
- Faixa de `valor_venda`: **R$ 3,50 a R$ 475,00**.
- Categorias após padronização: `Acessórios` 65, `Livros` 54, `Papelaria` 61.
- Cidades após remoção dos espaços: `Campinas` 70, `Santos` 60, `Sorocaba` 50.
- Pagamentos após preenchimento: `Cartão` 52, `Dinheiro` 56, `Não informado` 4, `Pix` 68.

## Possíveis próximas análises

1. Comparar receita por categoria e produto.
2. Acompanhar vendas e receita por data e cidade.
3. Comparar valor médio e quantidade de vendas por forma de pagamento.
