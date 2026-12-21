from airflow.decorators import dag, task
from airflow.providers.odbc.hooks.odbc import OdbcHook
from pendulum import datetime


@dag(
    dag_id="RevaliDev",
    start_date=datetime(2024, 1, 1),
    schedule=None,
    catchup=False,
)
def RevaliDev():

    @task
    def get_data():
        hook = OdbcHook(odbc_conn_id="Revali_dev",
                       driver="ODBC Driver 18 for SQL Server")

        rows = hook.get_records("""
            SELECT TOP 10 *
            FROM dbo.Test
        """)

        print(rows)

    get_data()


dag = RevaliDev()
