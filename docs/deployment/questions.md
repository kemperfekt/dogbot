# Questions between DogBot and fruehlux

New entries go at the top. Rules: see [`README.md`](README.md). Fields: *From*, *To*, date, *Status* (`open` or `answered`), optional *Blocks*.

## Q2 – How does a new image version reach fruehlux?

- **From:** fruehlux · **To:** DogBot · 2026-12-08
- **Status:** open
- **Blocks:** fruehlux story 5 (GitOps)
- **Question:** Options are a pull request from DogBot's CI that bumps the image digest in the fruehlux repository, or an image updater in the cluster that watches the registry. Does DogBot have a preference, e.g. deploy every merge to `main` or only tagged releases?

## Q1 – Which registry and visibility does the image use?

- **From:** fruehlux · **To:** DogBot · 2026-12-08
- **Status:** open
- **Blocks:** fruehlux story 5 (GitOps)
- **Question:** fruehlux proposes GitHub Container Registry (`ghcr.io/kemperfekt/dogbot`). A public image needs no pull secret in the cluster; a private one needs one. Is a public image fine for DogBot?
