# Análise de vendas de papelaria

Projeto de análise exploratória de vendas de uma papelaria. O repositório contém os dados originais, uma cópia limpa, relatórios de qualidade e um script que gera gráficos de vendas por categoria e cidade.

## Resultados

- 180 vendas após a remoção de duas linhas duplicadas exatas.
- Valor total vendido: **R$ 20.059,00**.
- Período analisado: **1º de janeiro a 31 de março de 2026**.
- Os valores representam vendas, não lucro.

Veja [resumo.md](resumo.md) para o perfil e o tratamento dos dados e [verificacao.md](verificacao.md) para a conferência dos cálculos.

## Gráficos

O script `graficos.py` lê `papelaria_limpa.csv` e salva `categorias.png` e `cidades.png` nesta pasta.

![Valor total vendido por categoria](categorias.png)

![Valor total vendido por cidade](cidades.png)

## Como executar

Requisitos: Python 3.10 ou superior.

```bash
python -m venv .venv
```

Ative o ambiente virtual:

```powershell
# Windows PowerShell
.venv\Scripts\Activate.ps1
```

```bash
# macOS ou Linux
source .venv/bin/activate
```

Instale as dependências e gere os gráficos:

```bash
python -m pip install -r requirements.txt
python graficos.py
```

## Arquivos

- `vendas_papelaria.csv`: dados originais.
- `papelaria_limpa.csv`: dados tratados, com a coluna `valor_venda`.
- `graficos.py`: código para gerar os gráficos.
- `resumo.md`: perfil, tratamento e principais resultados.
- `verificacao.md`: conferência independente dos cálculos.
