\# End-of-Day Securities Pricing Analytics Pipeline



\## Project Overview



This project demonstrates an end-to-end data engineering pipeline for processing End-of-Day (EOD) securities pricing data using Apache Airflow, PostgreSQL, Docker, and Python.



The pipeline performs:



\* Data Extraction

\* Data Transformation

\* Data Loading (ETL)

\* Workflow Orchestration with Airflow

\* Data Storage in PostgreSQL



The project simulates stock market pricing data for major technology companies such as Apple (AAPL), Microsoft (MSFT), and Google (GOOG).



\---



\## Tech Stack



\* Python

\* Apache Airflow 2.9.0

\* PostgreSQL 15

\* Docker \& Docker Compose

\* Pandas

\* SQLAlchemy



\---



\## Project Architecture



Data Source (CSV / Simulated Market Data)

↓

Extract

↓

Transform

↓

Load

↓

PostgreSQL

↓

Apache Airflow DAG



\---



\## Project Structure



eod-securities-pricing-analytics/



├── dags/



│   └── eod\_pipeline.py



├── screenshots/



│   ├── airflow\_home.png



│   ├── airflow\_graph.png



│   ├── airflow\_grid.png



│   ├── dag\_run\_success.png



│   ├── task\_instance\_success.png



│   ├── docker\_ps.png



│   ├── dag\_code\_1.png



│   └── dag\_code\_2.png



├── docker-compose.yaml



├── requirements.txt



└── README.md



\---



\## ETL Pipeline Workflow



\### Extract



The extract task creates stock market pricing data and stores it in a CSV file.



Sample Symbols:



\* AAPL

\* MSFT

\* GOOG



\---



\### Transform



The transform task:



\* Reads extracted data

\* Cleans data

\* Formats pricing values

\* Generates transformed dataset



\---



\### Load



The load task:



\* Connects to PostgreSQL

\* Creates stock\_prices table (if not available)

\* Loads transformed data into PostgreSQL



\---



\## Airflow DAG



DAG Name:



eod\_pipeline



Tasks:



1\. extract\_task

2\. transform\_task

3\. load\_task



Workflow:



extract\_task → transform\_task → load\_task



\---



\## Database Validation



\### DAG Run Status



```sql

SELECT dag\_id, state

FROM dag\_run;

```



Result:



```text

eod\_pipeline | success

```



\### Task Execution Status



```sql

SELECT dag\_id, task\_id, state

FROM task\_instance;

```



Result:



```text

extract\_task   | success

transform\_task | success

load\_task      | success

```



\---



\## Running the Project



\### Start PostgreSQL



```bash

docker compose up -d postgres

```



\### Initialize Airflow Database



```bash

docker compose run airflow-init

```



\### Start Airflow Services



```bash

docker compose up -d

```



\### Access Airflow UI



http://localhost:8080



Default Credentials:



Username: airflow



Password: airflow



\---



\## Screenshots



Include screenshots of:



\* Docker Containers Running

\* Airflow Home Page

\* DAG Graph View

\* DAG Grid View

\* Successful DAG Runs

\* Successful Task Instances

\* DAG Source Code



\---



\## Learning Outcomes



Through this project, I gained hands-on experience in:



\* Building ETL pipelines

\* Apache Airflow orchestration

\* PostgreSQL integration

\* Docker containerization

\* Workflow scheduling

\* Data validation and monitoring



\---



\## Author



Sushanth Reddy



Aspiring Data Engineer | Python Developer | ETL \& Data Pipeline Enthusiast



