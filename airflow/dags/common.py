from datetime import timedelta

from airflow.operators.bash import BashOperator

PROJECT = "/opt/airflow/project"
DBT = "dbt {cmd} --profiles-dir . --select {sel}"

default_args = {"retries": 2, "retry_delay": timedelta(minutes=3)}


def sh(task_id, cmd):
    return BashOperator(task_id=task_id, bash_command=f"cd {PROJECT} && {cmd}")


def dbt_layer(task_id, path):
    run = DBT.format(cmd="run", sel=path)
    test = DBT.format(cmd="test", sel=path)
    return sh(task_id, f"{run} && {test}")