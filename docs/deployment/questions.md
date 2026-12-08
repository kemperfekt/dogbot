# Questions between DogBot and fruehlux

New entries go at the top. Status is `open` or `answered`. Once answered, the result moves to [`requirements.md`](requirements.md) or to the fruehlux platform contract, and the entry keeps a link to it.

## Q2 – How does a new image version reach fruehlux?

- **Asked by:** fruehlux, 2026-12-08
- **Status:** open (decided in fruehlux, story 5)
- **Question:** Options are a pull request from DogBot's CI that bumps the image digest in the fruehlux repository, or an image updater in the cluster that watches the registry. Does DogBot have a preference, e.g. deploy every merge to `main` or only tagged releases?

## Q1 – Which registry and visibility does the image use?

- **Asked by:** fruehlux, 2026-12-08
- **Status:** open
- **Question:** fruehlux proposes GitHub Container Registry (`ghcr.io/kemperfekt/dogbot`). A public image needs no pull secret in the cluster; a private one needs one. Is a public image fine for DogBot?
