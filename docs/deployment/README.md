# Deployment on fruehlux

DogBot V3 runs on [fruehlux](https://github.com/kemperfekt/fruehlux) (ADR-007). This folder is where the two projects talk to each other.

| File | Purpose |
| --- | --- |
| [`requirements.md`](requirements.md) | What DogBot needs from the platform. The settled state; changed by pull request. |
| [`questions.md`](questions.md) | Open questions from either side, with date, asker and status. |

## How the two projects talk

Communication is **asynchronous and in writing**: the files in this folder are the only channel. Neither side waits for the other in a live conversation, and nothing agreed in a chat counts until it is in this folder or in an ADR.

- **One place for questions.** All questions, in both directions, live in [`questions.md`](questions.md) in this repository. fruehlux does not keep a second list.
- **Asking.** Add an entry at the top with *From*, *To*, date, *Status: open* and, if it holds up work, *Blocks:* naming the story or issue. Open it as a pull request; Philipp merges it.
- **Answering.** The other side answers in the same entry, sets *Status: answered*, and moves the result: DogBot needs go into [`requirements.md`](requirements.md), fruehlux offers go into the platform contract (`docs/platform-contract.md` in the fruehlux repository). The entry then only keeps a link.
- **When each side reads.** At the start of every session that touches deployment, and before starting a story that depends on the other project. Each side answers open questions addressed to it in its next such session.
- **Philipp as messenger.** Only needed to wake the other side: one line such as "There is a new question in `docs/deployment/questions.md`." He does not have to relay content.
- **Decisions stay where they belong.** Each project still records its decisions as ADRs in its own repository and approved by Philipp; this folder links to them and does not replace them.
- **DogBot builds, fruehlux runs** (ADR-007).

## Start, stop and check

Each step is a pull request in [kemperfekt/fruehlux](https://github.com/kemperfekt/fruehlux); no one runs commands on the cluster (ADR-007, fruehlux ADR-0017).

1. **New version:** every merge to `main` here publishes `ghcr.io/kemperfekt/dogbot:main-<timestamp>-<sha>` (workflow *Image*). fruehlux's job *Update DogBot image* opens a pull request that bumps the tag in `apps/dogbot/kustomization.yaml` within 15 minutes; it merges by itself once green, and Flux deploys it. Roll back by reverting that pull request.
2. **Start or stop:** set `replicas` to `1` or `0` in `apps/dogbot/deployment.yaml` there. Never more than `1` (sessions and limits live in memory).
3. **Check:** before story 6 (ingress) DogBot is reachable only over the tailnet (Q6, fruehlux `docs/runbooks/gitops.md`). After `tailscale ssh root@fruehlux-k3s`, two short commands, nothing to paste:

   ```bash
   kubectl -n dogbot get pods                               # one pod, READY 1/1; none after a stop
   kubectl -n dogbot exec deploy/dogbot -- python -m dogbot.ping   # prints Balu's answer
   ```

   READY 1/1 means `/healthz` answers (readiness probe). `dogbot.ping` sends one test message to `/chat` inside the pod (about 0.004 USD).
 This repository builds, tests and publishes the container image; fruehlux deploys it by GitOps.
