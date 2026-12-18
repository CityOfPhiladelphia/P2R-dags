from airflow.decorators import dag, task
from airflow.providers.microsoft.mssql.hooks.mssql import MsSqlHook
from pendulum import datetime


@dag(
    dag_id="mssql_select_dag",
    start_date=datetime(2024, 1, 1),
    schedule=None,
    catchup=False,
    tags=["mssql"],
)
def mssql_select_dag():

    @task
    def get_data():
        hook = MsSqlHook(mssql_conn_id="Revali_dev")

        sql = """
        SELECT *
        FROM dbo.Test
        """

        records = hook.get_records(sql)

        for row in records:
            print(row)

        return records

    get_data()


dag = mssql_select_dag()
