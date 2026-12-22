\# Mercado de trabalho formal de TI em Feira de Santana



Análise das movimentações formais de ocupações de tecnologia da informação em Feira de Santana (BA), com dados públicos do Novo CAGED.



\## Pergunta



Quantas admissões e desligamentos formais em ocupações de TI aconteceram em Feira de Santana, e qual foi o saldo mensal?



\## Por que este projeto



Estou começando minha carreira em tecnologia na região. Antes de buscar vagas, quis entender como o mercado formal de TI se comporta na cidade.



\## Fonte dos dados



\- \*\*Novo CAGED\*\*, microdados de movimentações, disponíveis no FTP do Ministério do Trabalho e Emprego (`ftp.mtps.gov.br/pdet/microdados/NOVO CAGED/`).

\- Período analisado: janeiro a outubro de 2026 (arquivos `CAGEDMOV202601` a `CAGEDMOV202610`).

\- Os arquivos são `.txt`, separados por `;` e codificados em UTF-8.



\## Metodologia



1\. Filtra o município de Feira de Santana pelo código IBGE de 6 dígitos (`291080`).

2\. Filtra as ocupações de TI pelos grupos da CBO 2002:

&#x20;  - `2123`: administradores de tecnologia da informação

&#x20;  - `2124`: analistas de tecnologia da informação

&#x20;  - `3171`: técnicos de tecnologia da informação

3\. Usa a coluna `saldomovimentação`: `1` para admissão e `-1` para desligamento.

4\. Soma os resultados por mês.



\## Resultados



| Mês | Movimentações | Admissões | Desligamentos | Saldo |

|---|---:|---:|---:|---:|

| 2026-01 | 25 | 11 | 14 | -3 |

| 2026-02 | 34 | 18 | 16 | 2 |

| 2026-03 | 26 | 15 | 11 | 4 |

| 2026-04 | 32 | 18 | 14 | 4 |

| 2026-05 | 22 | 10 | 12 | -2 |

| 2026-06 | 16 | 9 | 7 | 2 |

| 2026-07 | 26 | 10 | 16 | -6 |

| 2026-08 | 24 | 13 | 11 | 2 |

| 2026-09 | 21 | 8 | 13 | -5 |

| 2026-10 | 20 | 10 | 10 | 0 |

| \*\*Total\*\* | \*\*246\*\* | \*\*122\*\* | \*\*124\*\* | \*\*-2\*\* |



Em 10 meses, a média ficou em cerca de 25 movimentações por mês, com o saldo oscilando em torno de zero.



\## Limitações



\- \*\*Poucos registros por mês.\*\* Com números pequenos, uma variação de poucas vagas altera bastante o resultado.

\- \*\*Vínculos formais apenas.\*\* O CAGED não mostra trabalho informal nem vagas de TI contratadas por empresas de fora que trabalham remotamente.

\- \*\*Local do estabelecimento.\*\* Os dados contam vagas pelo município onde a empresa está registrada.

\- \*\*Classificação da ocupação.\*\* Depende do que a empresa declara na CBO.



\## Estrutura



```

src/

├── explorar\_colunas.py    # lê uma amostra e mostra as colunas do arquivo

├── analise\_ti\_feira.py    # análise de um único mês

└── analise\_ti\_serie.py    # análise de todos os meses da pasta data/raw

data/

├── raw/                   # arquivos originais do CAGED (não versionados)

└── processed/             # resultados intermediários

sql/                       # consultas SQL (em desenvolvimento)

site/                      # página com os resultados (em desenvolvimento)

```



\## Como executar



Requisitos: Python 3 e pandas.



```

pip install pandas

```



1\. Baixe os arquivos `CAGEDMOV\*.txt` do FTP do Ministério do Trabalho e Emprego.

2\. Coloque os arquivos em `data/raw/`.

3\. Execute a análise da série:



```

python src/analise\_ti\_serie.py

```



\## Próximos passos



\- Incluir salários de admissão das ocupações de TI.

\- Comparar Feira de Santana com Salvador e com a Bahia.

\- Publicar a página com os resultados em `site/`.



\## Autor



Iago Campos Bulhosa de Souza Santos, estudante de Ciência de Dados e Inteligência Artificial no SENAI Cimatec.

