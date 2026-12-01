KB002 - Azure VM High Memory Utilization
Keywords: vm, memory, high memory, available memory, performance

Symptoms
Available memory becomes critically low.
Application performance might degrade.
Memory pressure might result in application instability.
Investigation Procedure
Review memory telemetry.
Identify memory-intensive processes.
Check application logs.
Check recent deployments.
Validate whether memory consumption is increasing continuously.
Remediation Guidance
Do not restart production workloads without validating the affected process and required approval.

Escalation
Escalate to the application/support team if infrastructure evidence doesn't explain application memory consumption.
