# ADR-007: Hosting on fruehlux instead of Scalingo

- **Status:** Accepted
- **Date:** 2026-12-08
- **Decided by:** Philipp Kemper (merge of #37, 2026-12-08)
- **Supersedes:** ADR-004

## Context

ADR-004 chose Scalingo because V2 ran there and it offers deployment by push and a simple off switch. Since then the goal has changed: DogBot is to run on fruehlux ([kemperfekt/fruehlux](https://github.com/kemperfekt/fruehlux)), the author's own Kubernetes platform (k3s on one Hetzner Cloud server, built with Terraform, CI with security checks, GitOps delivery). fruehlux is meant to host the author's own applications; DogBot would be its first real one.

State of fruehlux on 2026-12-08: CI, the plan and apply pipeline and the k3s server are built, their setup is pending. GitOps (story 5), ingress with TLS (story 6) and applications (story 7) are planned; the platform MVP is targeted for the end of December 2026. fruehlux has no way yet to deliver an application from another repository and no secret management in the cluster.

DogBot itself is a small Python web API that calls the Anthropic API (ADR-006). It needs no database (ADR-003) and runs no model on its own hardware.

## Options

| Option | For | Against |
| --- | --- | --- |
| A: Stay on Scalingo (ADR-004) | Known, deploy by push, start and stop by command, no dependency on another project | Running costs per month while on; a second hosting world next to fruehlux; does not serve the goal of running own applications on fruehlux |
| B: fruehlux | One platform for all own applications; no extra running costs (the server runs anyway); DogBot becomes the real test case for fruehlux delivery | Depends on fruehlux stories 5 to 7; needs a container image, cross-repository delivery and secret management that do not exist yet |
| C: Scalingo for the MVP, fruehlux later | MVP independent of fruehlux | Builds and then throws away epic 5; two migrations of keys and URLs |

## Decision

Option B: V3 is hosted on fruehlux.

- **DogBot builds, fruehlux runs.** This repository builds and tests a container image and publishes it to a registry. fruehlux deploys it by GitOps; no one deploys by hand. How fruehlux picks up a new version is decided in fruehlux, not here.
- **Start and stop** means scaling the deployment between zero and one replica through a change in Git, not a manual command on the cluster.
- **Keys** live in the cluster as Kubernetes secrets, created from code without the plain key in any repository. Which tool does this is decided in fruehlux.
- **A local model** (if it ever comes) is not part of this decision: fruehlux excludes AI workloads from its MVP, and its server is too small for one.

## Consequences

- MVP criterion 3 changes from "starts and stops on Scalingo with one command each" to "is deployed to fruehlux by GitOps and can be started and stopped by a change in Git". `CLAUDE.md` guardrails 5 and 6 change accordingly.
- Epic 5 is rewritten once this ADR is accepted: 5.1 container image and registry instead of the Scalingo spike, 5.2 deployment through fruehlux GitOps, 5.3 start and stop by replica count, 5.4 key as a cluster secret.
- DogBot's MVP depends on fruehlux stories 5 to 7 and on a new fruehlux decision for secrets. Epics 0 to 4 do not depend on it and can run in parallel; locally, DogBot runs without fruehlux.
- DogBot is reachable only while the fruehlux cluster exists. Because fruehlux is built to be created and destroyed from code, this is acceptable for demos; it is not a high-availability setup.
- No additional running costs as long as DogBot fits on the existing server (4 GB RAM, shared with observability).
