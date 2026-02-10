from dags.tasksdk_runnable_01 import demo_pipeline

# Extract the wrapped task callables from the dag factory
dag_obj = demo_pipeline()
produce_task = dag_obj.task_dict["produce_items"]

