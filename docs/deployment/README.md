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
- **DogBot builds, fruehlux runs** (ADR-007). This repository builds, tests and publishes the container image; fruehlux deploys it by GitOps.
