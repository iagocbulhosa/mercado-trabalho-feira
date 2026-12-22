\# mercado-trabalho-feira







Estou começando minha carreira em tecnologia aqui em Feira de Santana, e quis entender como anda o mercado formal de TI da cidade antes de mandar currículo. Usei os microdados do Novo CAGED para ver quantas vagas de TI entraram e saíram aqui.







\## O que encontrei







De janeiro a outubro de 2026, foram 246 movimentações: 122 admissões e 124 desligamentos, com saldo de -2. Os números mudam bastante de um mês para outro, indo de 16 a 34 movimentações, então prefiro não tirar conclusões de um mês só.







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







\## Como fiz







Filtrei o município de Feira de Santana pelo código de 6 dígitos que o CAGED usa, `291080`. No começo, tentei o código de 7 dígitos do IBGE e nada foi encontrado, então vale conferir esse detalhe. Depois selecionei as ocupações de TI pelos grupos da CBO 2002: 2123 (administradores), 2124 (analistas) e 3171 (técnicos). Por fim, contei admissões e desligamentos com a coluna `saldomovimentação`, em que `1` é admissão e `-1` é desligamento.







Os arquivos do Novo CAGED são UTF-8. Lidos com outra codificação, os acentos saem errados.







\## Limitações







Os dados contam só vínculos formais, e o local de cada vaga é o da empresa registrada. Quem trabalha remoto para uma empresa de fora provavelmente não aparece aqui. E a análise depende do código de ocupação que cada empresa declara.







\## Como rodar







```

pip install pandas

```

Baixe os arquivos `CAGEDMOV\\\*.txt` no FTP do Ministério do Trabalho e Emprego, coloque-os em `data/raw/` e rode:

```

python src/analise\\\_ti\\\_serie.py

```

\## Próximos passos





Quero incluir os salários de entrada nessas ocupações e comparar Feira de Santana com Salvador e com a Bahia.







Feito por Iago Campos Bulhosa.





