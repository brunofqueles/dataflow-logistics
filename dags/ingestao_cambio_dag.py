
# --- 1. IMPORTAÇÃO 

from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import requests
import pandas as pd

# --- 2. CONFIGURAÇÃO DO AIRFLOW DAG ---

# --- 2. CONFIGURAÇÃO DO AIRFLOW DAG ---

with DAG(
    dag_id='ingestao_cambio_diaria',
    start_date=datetime(2023, 11, 25), 
    schedule='@daily',        # <-- CORREÇÃO: Mudar 'schedule_interval' para 'schedule'
    catchup=False,
    tags=['logistica', 'financeiro', 'ingestao'],
    default_args={
        'owner': 'airflow',
        'depends_on_past': False,
        'email_on_failure': False,
        'email_on_retry': False,
        'retries': 1,
    }
) as dag:
    
    # ... Tarefas