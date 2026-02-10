from airflow.sdk import dag, task
import pendulum
from typing import List, Dict


@dag(
    dag_id="tsdk_runnable_demo",
    schedule=None,
    start_date=pendulum.today("UTC").subtract(days=1),
    catchup=False,
    tags=["example", "tasksdk"],
)
def demo_pipeline():

    @task()
    def produce_items(logical_date=None) -> List[Dict]:
        """
        Produce a list of items to process.
        """
        
        # small deterministic example so unit tests can assert results
        return [
            {"id": "a", "value": 1},
            
            {"id": "b", "value": 2},
            {"id": "c", "value": 3},
        ]

    @task()
    def process_item(item: Dict, logical_date=None) -> Dict:
        """
        Process a single item. Make this idempotent and return an artifact
        dict so the aggregator can combine results.
        """
        
        # trivial compute that simulates real work
        processed = {
            "id": item["id"],
            "processed_value": item["value"] * 10
        }
        return processed
    
    @task()
    def aggregate(results: List[Dict], logical_date=None) -> Dict:
        """
        Aggregate processed results and product a small summary artifact.
        """
        total = sum(r["processed_value"] for r in results)
        summary = {
            "logical_date": str(logical_date),
            "count": len(results),
            "total": total
        }
        
        # In real code you might write this to object storage or a DB.
        return summary
    
    items = produce_items()
    processed = process_item.expand(item=items)  # dynamic mapping over items
    aggregate(processed)
    
dag = demo_pipeline()
