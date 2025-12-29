from airflow.decorators import dag, task
from airflow.sensors.base import PokeReturnValue
from datetime import datetime

@dag(
    start_date=datetime(2025,1,1),
    schedule='@daily',
    catchup=False,
    tags=['stock_market']
)

@task
def stock_market():
    print("Hello Ashu - this is a print statement")

stock_market()