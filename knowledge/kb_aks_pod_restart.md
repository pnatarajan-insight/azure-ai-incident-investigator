KB003 - AKS Pod Restart Investigation
Keywords: aks, kubernetes, pod, restart, crashloop, container

Symptoms
Kubernetes pods restart repeatedly.
Application availability might be affected.
Investigation Procedure
Check pod status.
Check restart count.
Review Kubernetes events.
Review container logs.
Validate pod CPU and memory constraints.
Check recent deployments.
Remediation Guidance
Do not restart or redeploy production workloads until the failure condition has been identified.

Escalation
Escalate to application or Kubernetes platform support when the documented infrastructure investigation is exhausted.
