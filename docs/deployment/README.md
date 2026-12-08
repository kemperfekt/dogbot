# Deployment on fruehlux

DogBot V3 runs on [fruehlux](https://github.com/kemperfekt/fruehlux) (ADR-007). This folder is where the two projects talk to each other.

| File | Purpose |
| --- | --- |
| [`requirements.md`](requirements.md) | What DogBot needs from the platform. The settled state; changed by pull request. |
| [`questions.md`](questions.md) | Open questions from either side, with date, asker and status. |

## How the exchange works

- **DogBot builds, fruehlux runs.** This repository builds, tests and publishes the container image. fruehlux deploys it by GitOps.
- **Questions go into `questions.md`** as a new entry with status `open`, by pull request in this repository.
- **The other side answers in the same entry** and sets the status to `answered`.
- **Answered questions move out.** What DogBot needs goes into `requirements.md`. What fruehlux offers goes into the platform contract in the fruehlux repository (`docs/platform-contract.md`). The entry then only keeps a link to where the answer went.
- Decisions on either side are still recorded as ADRs in their own repository; this folder links to them and does not replace them.
