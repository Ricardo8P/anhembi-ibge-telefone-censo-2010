# Anhembi Morumbi 2022 A3 — IBGE: Domicílios por existência de telefone (Censo 2010)

Trabalho A3 de **Sistemas de Informação** — Universidade Anhembi Morumbi, campus Paulista, período noturno (2022).
Aluno: **Ricardo Passos**.

▶️ Vídeo da apresentação (versão com áudio corrigido): https://youtu.be/6ZSTQOBPOhQ

## O que foi feito

Análise de dados do **IBGE (Censo Demográfico 2010)** sobre **domicílios particulares permanentes, por existência de telefone**, segundo as Grandes Regiões e as Unidades da Federação, nas categorias:

- só telefone fixo;
- só telefone celular;
- telefone fixo e celular;
- sem nenhum dos dois.

### 1. Excel

- Seleção e organização da base de dados do IBGE;
- **Tabela dinâmica** comparando regiões e categorias;
- **Gráfico de radar** por região, filtrando domicílios sem telefone, só com celular, só com fixo e com ambos — o Sudeste concentrava os maiores números;
- Recorte dos quatro estados do Sudeste: Espírito Santo, Minas Gerais, Rio de Janeiro e São Paulo.

### 2. Python (Google Colab)

Refazendo a análise em Python, como ensinado no vídeo:

- Importação das bibliotecas e leitura da planilha do Excel com **pandas**;
- Tratamento dos dados (sem células em branco) e agrupamento com `groupby`;
- **Mapa de calor**, **gráfico de colunas**, **boxplot** e **regressão linear**;
- Confirmação do resultado do Excel: predominância do celular sobre o telefone fixo nos domicílios brasileiros em 2010.

## Conclusão

Dados do IBGE/Censo ajudam empresas — por exemplo, uma empresa de telefonia — a entender o mercado por região, estado e cidade, planejar investimentos, marketing e atendimento ao público. Na época do trabalho, o autor também atuava como recenseador nas horas vagas.

## Como executar o código

1. Baixe a tabela do IBGE (Censo 2010 — domicílios particulares permanentes por existência de telefone) em formato de planilha (`.xlsx` ou `.csv`).
2. Instale as dependências:

   ```bash
   pip install -r requirements.txt
   ```

3. Rode apontando para a sua planilha:

   ```bash
   python analise_ibge_telefone.py caminho/para/planilha_ibge.xlsx
   ```

   No Google Colab, faça upload da planilha (ou monte o Google Drive, como no vídeo) e ajuste o caminho.

O script **não traz dados embutidos**: ele lê a planilha que você fornecer, identifica as colunas de região/UF e das quatro categorias de telefone, e gera os gráficos em `graficos/`.

## Estrutura

- `analise_ibge_telefone.py` — código Python da análise (pandas, mapa de calor, colunas, boxplot, regressão linear e dados para o gráfico de radar);
- `requirements.txt` — dependências.

## Fonte dos dados

IBGE — Censo Demográfico 2010.

> Nota: o vídeo original de 2022 tinha o áudio muito baixo/inaudível. Em dezembro de 2026 a apresentação foi transcrita e a narração recriada com voz sintetizada a partir do roteiro original, sem música de fundo; a imagem é a original e o vídeo antigo ficou como não listado, como registro.
