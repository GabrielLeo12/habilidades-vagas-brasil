# 🧩 Habilidades mais pedidas nas vagas do Brasil: 18.345 vagas de 10 áreas (Indeed Brasil)

> Projeto 5 da série. Os projetos anteriores olharam só para vagas de dados. Este olha para o mercado inteiro: **10 áreas, 18.345 vagas de 7.848 empresas**. A pergunta é quais ferramentas e habilidades cada área pede e o que todas têm em comum.

🔗 **Dashboard interativo:** [gabrielleo.com.br/projetos/habilidades.html](https://gabrielleo.com.br/projetos/habilidades.html)

![Resumo](outputs/graficos/resumo_capa.png)

## 📌 Resultados

| Área | Vagas | Top 5 habilidades (% das vagas da área) |
|---|---:|---|
| Dados | 906 | SQL 74% · Python 60% · Power BI 49% · IA 33% · Excel 29% |
| Tecnologia | 2.164 | SQL 36% · Git 30% · Inglês 24% · IA 22% · JavaScript / TypeScript 21% |
| Finanças | 2.874 | Conciliações 57% · Excel 57% · SPED / obrigações fiscais 29% · ERP 29% · Pacote Office 16% |
| RH | 1.407 | Folha de pagamento 50% · Excel 39% · Legislação trabalhista 32% · Pacote Office 22% · eSocial 18% |
| Vendas | 3.305 | CRM 36% · Excel 15% · CNH 13% · Pacote Office 12% · Disponibilidade para viajar 9% |
| Marketing | 1.879 | CRM 24% · Excel 23% · Canva 19% · IA 19% · Meta Ads 19% |
| Operações e logística | 2.154 | Excel 55% · ERP 24% · Pacote Office 20% · Inglês 18% · Power BI 17% |
| Atendimento e CS | 1.233 | CRM 24% · Excel 18% · Pacote Office 15% · Inglês 10% · IA 7% |
| Produto e design | 742 | IA 35% · Photoshop / Illustrator 33% · Figma 21% · Inglês 20% · Scrum / Ágil 20% |
| Administrativo | 1.681 | Excel 44% · Pacote Office 31% · Inglês 8% · Conciliações 6% · ERP 5% |

**Principais achados**
- **Excel aparece em 31% de todas as vagas**, a habilidade mais pedida somando as 10 áreas. Passa da metade em Finanças (57%) e Operações (55%); em Tecnologia, só 6%.
- **IA já aparece em 11% das vagas, quase o dobro de Python (6%).** Quem mais pede é Produto e design (35%), à frente de Dados (33%), Tecnologia (22%) e Marketing (19%).
- **Power BI saiu da área de dados:** 17% das vagas de Operações e 12% das de Finanças.
- **Vendas:** CRM em 36% das vagas e CNH em 13%, mais que inglês (9%).
- **Inglês** está em 13% das vagas: 26% em Dados, 24% em Tecnologia, 20% em Produto e design, 18% em Operações.

| | |
|---|---|
| ![Top 3 por área](outputs/graficos/resumo_top3.png) | ![Mapa transversal](outputs/graficos/resumo_mapa.png) |

**Funil:** 47.071 anúncios coletados → 23.152 sem repetidos → 18.773 das 10 áreas → 18.722 com descrição → **18.345** publicados até 90 dias antes da coleta. Tabelas completas em `outputs/tabelas/`.

## ❓ Perguntas
1. Quais são as 10 habilidades mais pedidas em cada área?
2. O que todas as áreas pedem? Excel, Pacote Office, inglês, IA, SQL, Power BI, CNH…
3. Em quais áreas a IA já virou requisito?
4. Quais sistemas o mercado brasileiro usa: SAP ou Totvs? Salesforce, HubSpot ou RD Station?
5. Quais habilidades aparecem fora da área "de origem" (ex.: SQL em Marketing, Salesforce em Atendimento)?

## 🗂️ As 10 áreas
| Área | Termos de busca (Indeed Brasil) |
|---|---|
| Dados | analista de dados, cientista de dados, engenheiro de dados, analista de BI, data analyst |
| Tecnologia | desenvolvedor, programador, analista de sistemas, analista de suporte técnico, devops |
| Finanças | analista financeiro, contador, analista contábil, assistente financeiro, analista fiscal |
| RH | analista de RH, recursos humanos, recrutador, departamento pessoal, business partner RH |
| Vendas | vendedor, executivo de vendas, representante comercial, consultor comercial, SDR |
| Marketing | analista de marketing, marketing digital, social media, analista de growth, tráfego pago |
| Operações e logística | analista de logística, supply chain, analista de operações, comprador, analista de PCP |
| Atendimento e CS | atendimento ao cliente, customer success, analista de sucesso do cliente, SAC, suporte ao cliente |
| Produto e design | product manager, product owner, UX designer, designer gráfico, product designer |
| Administrativo | assistente administrativo, auxiliar administrativo, analista administrativo, recepcionista, secretária |

**A área vem do título da vaga, não do termo de busca.** Uma busca por "recursos humanos" pode trazer "Analista de Dados de RH", e essa vaga entra em Dados. As regras ficam em `src/config.py` (`REGRAS_AREA`), e a tabela `area_busca_x_area_titulo.csv` mostra de onde veio cada vaga. As vagas brasileiras dos projetos 2 e 3 também entram, se as pastas estiverem ao lado desta.

## ⚙️ Como foi feito

| Etapa | O que acontece | Arquivo |
|---|---|---|
| 1. Coleta | 50 buscas no Indeed Brasil, vagas dos últimos 90 dias | `src/coleta.py` |
| 2. Limpeza | Remove repetidas, classifica área, senioridade e modelo de trabalho, marca ~70 habilidades e detecta pedidos de IA | `src/limpeza.py`, `src/ia.py` |
| 3. Validação | Amostras de títulos por área e de trechos por habilidade | `src/validacao.py` |
| 4. Análise | Top 10 por área, mapa de habilidades transversais, IA por área, sistemas, surpresas | `src/analise.py`, `src/graficos.py` |

**Métrica:** % das vagas da área que citam a habilidade, buscada com regex no título e na descrição (texto minúsculo e sem acento).

**Habilidades:** cerca de 70, em grupos:
- **Transversais:** Excel, Pacote Office, inglês, Power BI, SQL, Python, CNH, automação.
- **Sistemas de gestão (ERP):** SAP, Totvs, Senior, Sankhya.
- **CRM:** Salesforce, HubSpot, RD Station, Zendesk.
- **Por área:** Google Ads, Gupy, eSocial, SPED, AWS, React, Figma, Jira…

**IA:** usa a mesma regra do projeto 3 ([ia-vagas-dados](https://github.com/GabrielLeo12/ia-vagas-dados)). Só conta quando a vaga pede IA do candidato (requisitos, tarefas ou diferenciais), não quando a empresa só se apresenta como "movida a IA".

**Cuidados com falsos positivos** (todos ajustados depois de ler amostras):
- "CLT" quase sempre é o tipo de contrato, não conhecimento de legislação. Por isso, só conta "legislação trabalhista" ou "conhecimento em CLT".
- "Snowflake" pode ser o conceito "snowflake schema", e não a ferramenta.
- "Go" pode ser só uma palavra comum. Só conta quando aparece como linguagem.
- "Ágil" quase sempre é adjetivo ("atendimento ágil"). Só conta Scrum, Kanban, "metodologias ágeis" ou "agile".
- Nome da consultoria entre parênteses no título ("Analista Financeiro (Navi RH)") era lido como área. O texto entre parênteses é ignorado na classificação.
- "Conciliação" inclui bancária e contábil; "CRM" e "ERP" contam a menção ao tipo de sistema, além das marcas (Salesforce, SAP…), que têm linha própria.

## 🚀 Como rodar
```bash
pip install -r requirements.txt
python main.py                     # coleta (1 a 2 horas) + análise
python main.py --pular-coleta      # refaz a análise com os CSVs de data/raw/
python main.py --area "Marketing"  # completa uma área e refaz tudo
```

## ⚠️ Limitações
- **Só Indeed**, e só vagas ativas no dia da coleta.
- **Menção não é exigência:** a habilidade pode estar como requisito, diferencial ou só citada.
- **Área pelo título:** títulos genéricos ("Analista Pleno") ficam de fora.
- **Termos de busca definem a amostra:** cada área é representada pelos 5 termos escolhidos, não por todas as vagas da área.

---
Feito por **Gabriel Leonardelli** · [gabrielleo.com.br](https://gabrielleo.com.br) · Dados: vagas públicas do Indeed Brasil, coletadas com [JobSpy](https://github.com/speedyapply/JobSpy).
