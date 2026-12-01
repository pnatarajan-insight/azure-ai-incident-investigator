KB002 - Azure VM High Memory Utilization
Resource-Type: virtual-machine
Issue-Type: high-memory
Keywords: memory, high memory, low memory, available memory, memory pressure, memory utilization

Symptoms
Available memory becomes critically low.
Application performance might degrade.
Memory pressure might cause workload instability.
Investigation Procedure
Review guest memory telemetry.
Identify memory-intensive processes.
Review application logs.
Check recent deployments.
Determine whether memory consumption is continuously increasing.
Remediation Guidance
Do not restart production workloads without identifying the affected workload and obtaining required approval.

Escalation
Escalate to the application/support team if infrastructure evidence doesn't explain the memory consumption.
