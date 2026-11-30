from datetime import timedelta

from azure.identity import DefaultAzureCredential
from azure.monitor.query import LogsQueryClient


def get_vm_heartbeat(workspace_id, vm_name):

    credential = DefaultAzureCredential()

    client = LogsQueryClient(
        credential
    )

    query = f"""
    Heartbeat
    | where Computer =~ "{vm_name}"
    | project TimeGenerated, Computer, OSType, ComputerEnvironment
    | order by TimeGenerated desc
    | take 20
    """

    response = client.query_workspace(
        workspace_id=workspace_id,
        query=query,
        timespan=timedelta(hours=1)
    )

    heartbeat_records = []

    if response.tables:

        table = response.tables[0]

        for row in table.rows:

            heartbeat_records.append({
                "timestamp": row[0],
                "computer": row[1],
                "os_type": row[2],
                "environment": row[3]
            })

    return heartbeat_records

def get_vm_cpu_performance(workspace_id, vm_name):

    credential = DefaultAzureCredential()

    client = LogsQueryClient(
        credential
    )

    query = f"""
    Perf
    | where Computer =~ "{vm_name}"
    | where CounterName =~ "% Processor Time"
    | project TimeGenerated, Computer, ObjectName,
              CounterName, InstanceName, CounterValue
    | order by TimeGenerated desc
    """

    response = client.query_workspace(
        workspace_id=workspace_id,
        query=query,
        timespan=timedelta(hours=1)
    )

    cpu_records = []

    if response.tables:

        table = response.tables[0]

        for row in table.rows:

            cpu_records.append({
                "timestamp": row[0],
                "computer": row[1],
                "object_name": row[2],
                "counter_name": row[3],
                "instance_name": row[4],
                "counter_value": row[5]
            })

    return cpu_records

def summarize_cpu_performance(cpu_records):

    if not cpu_records:
        return {
            "sample_count": 0,
            "average_cpu": None,
            "maximum_cpu": None
        }

    values = [
        record["counter_value"]
        for record in cpu_records
    ]

    return {
        "sample_count": len(values),
        "average_cpu": sum(values) / len(values),
        "maximum_cpu": max(values)
    }
