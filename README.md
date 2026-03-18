# Modern Data Engineering Pipeline

Arquitetura de Dados com Python (ETL + Data Lake + Data Warehouse)

---

# Visão Geral

Este projeto demonstra a construção de uma **plataforma moderna de engenharia de dados**, simulando um pipeline de dados utilizado em ambientes corporativos.

O objetivo do projeto é mostrar como dados podem ser:

1. Coletados de uma fonte externa (API)
2. Processados e limpos
3. Estruturados em camadas de Data Lake
4. Carregados em um Data Warehouse
5. Preparados para consumo por ferramentas de análise e BI

Este tipo de arquitetura é comum em empresas orientadas a dados e segue boas práticas utilizadas por times de **Data Engineering e Analytics Engineering**.

---

# Objetivo do Projeto

Demonstrar na prática a construção de um **pipeline ETL completo** utilizando Python e boas práticas de engenharia de dados.

O pipeline realiza:

* Ingestão de dados via API
* Processamento e limpeza de dados
* Organização em camadas de Data Lake
* Persistência em Data Warehouse
* Preparação para análise em ferramentas de BI

---

# Arquitetura da Solução

A arquitetura do projeto segue um modelo amplamente utilizado em plataformas modernas de dados.

Fonte de dados
↓
Pipeline de ingestão (Python)
↓
Data Lake
• Bronze → dados brutos
• Silver → dados tratados
• Gold → dados analíticos
↓
Data Warehouse (PostgreSQL)
↓
Consumo em ferramentas de BI

---

# Estrutura do Projeto

```
data-engineering-project

dags/
    pipeline_dados.py

src/
    extract.py
    transform.py
    load.py

data/
    bronze/
    silver/
    gold/

database/
    create_tables.sql

docker/
    docker-compose.yml

pipeline.py

requirements.txt

README.md
```

---

# Camadas de Dados

## Bronze Layer

A camada **Bronze** armazena os dados brutos exatamente como foram extraídos da fonte.

Características:

* dados sem transformação
* histórico preservado
* base para processamento posterior

Exemplo:

```
data/bronze/raw_data.csv
```

---

## Silver Layer

A camada **Silver** contém dados limpos e padronizados.

Transformações aplicadas:

* remoção de duplicidades
* tratamento de valores nulos
* padronização de colunas

Exemplo:

```
data/silver/clean_data.csv
```

---

## Gold Layer

A camada **Gold** contém dados preparados para análise.

Essa camada normalmente contém:

* métricas agregadas
* modelos analíticos
* tabelas dimensionais

Esses dados são utilizados por dashboards e relatórios.

---

# Pipeline ETL

O pipeline foi dividido em três etapas principais.

---

## 1️⃣ Extração de Dados

Arquivo:

```
src/extract.py
```

Responsável por coletar dados da API externa.

Processo:

* requisição HTTP para API
* conversão do JSON em DataFrame
* armazenamento na camada Bronze

---

## 2️⃣ Transformação de Dados

Arquivo:

```
src/transform.py
```

Responsável por limpar e preparar os dados.

Transformações aplicadas:

* remoção de duplicatas
* preenchimento de valores nulos
* padronização da estrutura dos dados

Resultado salvo na camada Silver.

---

## 3️⃣ Carga de Dados

Arquivo:

```
src/load.py
```

Responsável por inserir os dados tratados no banco PostgreSQL.

Processo:

* conexão com banco de dados
* inserção de registros
* confirmação da transação

---

# Orquestração de Pipeline

Arquivo:

```
dags/pipeline_dados.py
```

O projeto inclui um exemplo de **orquestração com Apache Airflow**.

O Airflow permite:

* agendar pipelines
* monitorar execução
* controlar dependências entre tarefas

Pipeline executado:

Extract → Transform → Load

---

# Data Warehouse

Banco utilizado:

PostgreSQL

Estrutura inicial:

```
database/create_tables.sql
```

Tabela criada:

```
characters
```

Colunas:

* id
* name
* species

---

# Docker

Arquivo:

```
docker/docker-compose.yml
```

Utilizado para subir rapidamente um banco PostgreSQL.

Executar:

```
docker-compose up -d
```

---

# Como Executar o Projeto

## 1 Instalar dependências

```
pip install -r requirements.txt
```

---

## 2 Iniciar banco de dados

Se estiver utilizando Docker:

```
docker-compose up -d
```

---

## 3 Criar tabelas

Executar o script SQL:

```
database/create_tables.sql
```

---

## 4 Executar pipeline

```
python pipeline.py
```

---

# Tecnologias Utilizadas

Python
Pandas
Requests
PostgreSQL
Docker
Apache Airflow

---

# Possíveis Evoluções do Projeto

Este projeto pode ser expandido para incluir:

* ingestão em tempo real com Kafka
* processamento distribuído com Spark
* armazenamento em Data Lake na nuvem
* pipelines CI/CD
* integração com ferramentas de BI

---

# Autor

Projeto desenvolvido como demonstração de arquitetura de dados utilizando Python.

Autor: Paulo Beni

Foco em engenharia de dados, analytics e plataformas de dados modernas.

---

# Licença

Este projeto é destinado a fins educacionais e demonstração de arquitetura de dados.
