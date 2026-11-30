from app.log_client import (
    get_vm_heartbeat,
    get_vm_cpu_performance,
    summarize_cpu_performance
)



workspace_id = "b2215370-51e8-4c04-ae08-96e3ad400858"

vm_name = "ubuntu-testvm01"


records = get_vm_heartbeat(
    workspace_id,
    vm_name
)


print("VM Heartbeat Evidence")
print("=====================")


if not records:

    print(
        f"No Heartbeat records found for VM: {vm_name}"
    )

else:

    for record in records:

        print()
        print(f"Time        : {record['timestamp']}")
        print(f"Computer    : {record['computer']}")
        print(f"OS Type     : {record['os_type']}")
        print(f"Environment : {record['environment']}")

cpu_records = get_vm_cpu_performance(
    workspace_id,
    vm_name
)


print()
print("VM CPU Performance Evidence")
print("===========================")


if not cpu_records:

    print(
        f"No CPU performance records found for VM: {vm_name}"
    )

else:

    for record in cpu_records:

        print(
            f"{record['timestamp']} "
            f"Instance: {record['instance_name']} "
            f"CPU: {record['counter_value']:.2f}"
        )


cpu_summary = summarize_cpu_performance(
    cpu_records
)

print()
print("Log Analytics CPU Summary")
print("=========================")

print(f"Samples     : {cpu_summary['sample_count']}")
print(f"Average CPU : {cpu_summary['average_cpu']}")
print(f"Maximum CPU : {cpu_summary['maximum_cpu']}")
