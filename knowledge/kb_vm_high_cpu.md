KB001 - Azure VM Sustained High CPU
Keywords: vm, cpu, high cpu, processor, performance

Symptoms
Azure VM CPU remains above 90% for 15 minutes.
Application response time might increase.
Azure Monitor high CPU alert might be triggered.
Investigation Procedure
Confirm CPU utilization and duration in Azure Monitor.
Review guest CPU telemetry from Log Analytics.
Check available memory.
Identify CPU-intensive processes.
Review relevant operating system and application logs.
Check recent deployments and configuration changes.
Remediation Guidance
Do not restart a production service solely because CPU utilization is high.

Identify the workload causing the CPU pressure before performing remediation.

Follow the required application-owner approval procedure before restarting production application services.

Escalation
If infrastructure evidence doesn't identify the cause, engage the appropriate application/support team.
