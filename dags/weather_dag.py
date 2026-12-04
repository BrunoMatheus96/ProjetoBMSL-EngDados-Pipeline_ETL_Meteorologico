import sys
sys.path.insert(0, '/opt/airflow')  # Adiciona o diretório src ao sys.path para importações relativas

import pandas as pd
from airflow.sdk import dag, task
from datetime import datetime, timedelta

from src.load_data_api import load_weather_data
from src.extract_data_api import extract_weather_data
from src.transform_data_api import data_transformations

@dag(
    dag_id='weather_pipeline',
    default_args={
        'owner': 'airflow',
        'depends_on_past': False,
        'retries': 2,
        'retry_delay': timedelta(minutes=5)
        
    },
    description='Pipeline ETL - Clima SP',
    schedule='0 */1 * * * ',
    start_date=datetime(2026, 12, 3),
    catchup=False,
    tags=['weather', 'etl']
)
def weather_pipeline():
    
    @task
    def extract():
       extract_weather_data(city='Sao Paulo')
        
    @task
    def transform():
        df = data_transformations()
        df.to_parquet('/opt/airflow/data/temp_data.parquet', index=False)
        
    @task 
    def load():
        df = pd.read_parquet('/opt/airflow/data/temp_data.parquet')
        load_weather_data('sp_weather', df)
        
    extract() >> transform() >> load()

weather_pipeline()