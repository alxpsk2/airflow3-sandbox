from airflow.sdk import dag
from airflow.sdk import task
import pendulum


@dag(
    dag_id="minimal_tasksdk",
    schedule=None,
    start_date=pendulum.today("UTC").subtract(days=1),
)
def pipeline():

    @task()
    def hello(logical_date=None):
        print(f"Hello from Task SDK at {logical_date}")
        print("----- this was a pain in the ass ------")
        return "ok"

    @task()
    def echo(val):
        print("----- here it comes.... -------")
        print(f"Echo: {val}")
        return val

    echo(hello())


dag = pipeline()
