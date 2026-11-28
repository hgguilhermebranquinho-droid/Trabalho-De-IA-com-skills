# Perfil e tratamento: vendas_papelaria.csv

## Estrutura e qualidade encontrados

- Arquivo original: **182 linhas × 8 colunas**; uma linha por venda e `id_venda` como identificador.
- `id_venda` tinha 2 valores repetidos, envolvendo 4 linhas; todas as repetições eram duplicatas exatas. Foram removidas **2 linhas** duplicadas. Restam **180 vendas** e todos os IDs são únicos.
- `cidade`: **6 valores** tinham espaços no início ou no fim.
- `categoria`: variação de maiúsculas/minúsculas em **3 linhas** (por exemplo, `acessórios`); as categorias pertencem a Livros, Papelaria e Acessórios.
- `forma_pagamento`: **4 valores vazios**.
- Campos vazios no original: `forma_pagamento` 4; demais colunas **0**.
- Datas válidas: 182 de 182; intervalo de **2026-01-01 a 2026-03-31**. Datas inválidas: 0.
- `quantidade`: mínimo 1, máximo 5; quantidade zero/negativa: 0/0.
- `preco_unitario`: mínimo 3.50, máximo 95.00; preço zero/negativo: 0/0.
- Valores numéricos ou datas inválidos: 0 linha(s) com número inválido e 0 com data inválida.

## Tratamento aplicado na cópia

- Removidas somente duplicatas exatas de todas as colunas da venda original; linhas apenas com o mesmo `id_venda` não seriam removidas.
- Removidos espaços no início e no fim de `cidade`.
- Padronizadas as categorias para `Livros`, `Papelaria` e `Acessórios`, sem diferenciar maiúsculas/minúsculas.
- Pagamento vazio preenchido com `Não informado`.
- Adicionada `valor_venda`, calculada como `quantidade × preco_unitario`, com duas casas decimais.
- O arquivo original foi preservado. A cópia foi salva em `papelaria_limpa.csv`.

## Resultado da cópia limpa

- **180 linhas × 9 colunas**.
- Soma de `valor_venda`: **20059.00**.
- Categorias: Acessórios (65), Livros (54), Papelaria (61).
- Formas de pagamento: Cartão (52), Dinheiro (56), Não informado (4), Pix (68).
- Cidades: Campinas (70), Santos (60), Sorocaba (50).
