KB003 - AKS Pod Restart Investigation
Resource-Type: aks
Issue-Type: pod-restart
Keywords: aks, kubernetes, pod, restart, pod restart, crashloop, crashloopbackoff, container restart

Symptoms
Kubernetes pods repeatedly restart.
Application availability might be affected.
Investigation Procedure
Check pod status.
Check restart count.
Review Kubernetes events.
Review container logs.
Validate CPU and memory constraints.
Check recent deployments.
Remediation Guidance
Do not restart or redeploy production workloads until the failure condition has been investigated.

Escalation
Escalate to application or Kubernetes platform support after documented infrastructure investigation is exhausted..
