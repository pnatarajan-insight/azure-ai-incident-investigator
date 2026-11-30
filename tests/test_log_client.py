from app.log_client import (
    get_vm_heartbeat,
    get_vm_cpu_performance,
    summarize_cpu_performance,
    get_vm_memory_performance,
    summarize_memory_performance
)


workspace_id = "b2215370-51e8-4c04-ae08-96e3ad400858"

vm_name = "ubuntu-testvm01"


# Heartbeat

heartbeat_records = get_vm_heartbeat(
    workspace_id,
    vm_name
)


print("Heartbeat Evidence")
print("==================")

print(
    f"Heartbeat Records: {len(heartbeat_records)}"
)


# Guest CPU

cpu_records = get_vm_cpu_performance(
    workspace_id,
    vm_name
)

cpu_summary = summarize_cpu_performance(
    cpu_records
)


print()
print("Guest CPU Evidence")
print("==================")

print(
    f"Samples     : {cpu_summary['sample_count']}"
)

print(
    f"Average CPU : {cpu_summary['average_cpu']}"
)

print(
    f"Maximum CPU : {cpu_summary['maximum_cpu']}"
)


# Memory

memory_records = get_vm_memory_performance(
    workspace_id,
    vm_name
)

memory_summary = summarize_memory_performance(
    memory_records
)


print()
print("Guest Memory Evidence")
print("=====================")

print(
    f"Samples                  : "
    f"{memory_summary['sample_count']}"
)

print(
    f"Average Available Memory : "
    f"{memory_summary['average_available_memory']}"
)

print(
    f"Minimum Available Memory : "
    f"{memory_summary['minimum_available_memory']}"
)
