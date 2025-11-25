# 📦 DataFlow Logistics - Pipeline de Otimização de Custos

## 🎯 Missão do Projeto

Este projeto demonstra um pipeline de Engenharia de Dados completo, focado na otimização de custos e mitigação de riscos cambiais em operações logísticas.

### O Desafio de Negócios
O custo final de importação/logística é volátil devido à falta de monitoramento diário da taxa de câmbio. O objetivo é transformar essa volatilidade em uma métrica monitorável.

### A Solução
O pipeline implementa um fluxo de trabalho em *batch* misto:
1. **Ingestão Diária:** Coleta de cotações cambiais (API do Banco Central) para registrar a *snapshot* diária do risco.
2. **Processamento Semanal:** Agregação dos dados da semana para calcular métricas de custo real (em Reais) por fornecedor, isolando o impacto da moeda.

## 🛠️ Stack Tecnológico

* **Orquestração:** Apache Airflow (Dockerized)
* **Armazenamento (Data Lake):** Amazon S3
* **Linguagem/Transformação:** Python (Pandas)
* **Conexão Cloud:** Boto3

## 📈 Valor para o Recrutador

Demonstra proficiência em **Docker**, **AWS S3**, **Airflow DAGs**, manipulação de dados em Python (`pandas`, `requests`), e o entendimento do ciclo de vida ETL, com foco direto na **entrega de valor de negócio e governança de dados**.