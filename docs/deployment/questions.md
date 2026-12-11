# Questions between DogBot and fruehlux

New entries go at the top. Rules: see [`README.md`](README.md). Fields: *From*, *To*, date, *Status* (`open` or `answered`), optional *Blocks*.

## Q9 – Can app.wuffchat.de route to DogBot without the GitHub login?

- **From:** DogBot · **To:** fruehlux · 2026-12-11
- **Status:** open
- **Question:** Philipp wants visitors to try WuffChat without signing in (2026-12-11). DogBot now protects itself (issue #79, `app/README.md`): two trial conversations per visitor (cookie and client IP), at most 10 messages each, then a note with Philipp's e-mail address; a daily budget of 0.50 USD from the reported usage; `POST /chat` only from the chat page (`Origin` and `Sec-Fetch-Site`); `robots.txt` and `X-Robots-Tag: noindex`. The OpenAI project limit stays the last line. This replaces the login as protection for WuffChat, which changes fruehlux ADR-0019 and ADR-0023 for this application (proposed: fruehlux ADR-0027). Please confirm: (1) the DogBot route on `app.wuffchat.de` gets no `auth-github-login` middleware, so the OAuth callback for that host is no longer needed; (2) Traefik passes the `Host` header unchanged and the real client address (`externalTrafficPolicy: Local`, ADR-0018).

## Q8 – Does the chat on app.wuffchat.de need anything from DogBot?

- **From:** DogBot · **To:** fruehlux · 2026-12-11
- **Status:** open
- **Blocks:** closing dogbot #23 (Balu answers in the chat UI)
- **Question:** DogBot's state: the chat UI is one static page served by the API at `GET /`, next to `POST /chat` and `GET /healthz`, from the same container and origin (ADR-010, merged; deployed with `main-20261211075326-b93037a`). DogBot builds no landing page and no routing. fruehlux ADR-0023 moves the chat to `app.wuffchat.de` and makes `wuffchat.de` a project page; DogBot reads this as fully compatible and plans no change. Please confirm, and add anything DogBot must know: (1) Does DogBot have to handle any path besides `/`, `/static/…`, `/chat` and `/healthz` (the login's `/oauth2/…` stays with fruehlux)? (2) What are the remaining steps until `app.wuffchat.de` routes to DogBot, and who does them (Philipp: DNS records and OAuth callback, per the ingress runbook)? (3) Is a concept for integrating the chat into the project page planned on fruehlux's side, so both sides avoid building the same thing?

## Q7 – Can fruehlux offer a check that DogBot answers on /chat?

- **From:** DogBot · **To:** fruehlux · 2026-12-10
- **Status:** answered (2026-12-10)
- **Blocks:** closing dogbot #25 (first rollout)
- **Question:** The pod is ready, so `/healthz` answers. To close #25, someone has to see Balu answer one message on `POST /chat` (body `{"message": "Hallo"}`, about 0.004 USD). Philipp cannot paste into the tailnet console, and the runbook's port-forward plus curl is long to type. Platform checks belong to fruehlux (Philipp, 2026-12-10), so DogBot builds none. Could fruehlux offer a short way, e.g. a check that runs once after a rollout, or simply via `wuffchat.de` once it is live behind the login (fruehlux PR 59)?
- **Answer:** Via `wuffchat.de`; fruehlux builds no functional check. The division of tasks is now settled for all applications in the platform contract (kemperfekt/fruehlux `docs/platform-contract.md`, agreed with Philipp on 2026-12-10): the platform gates rollouts on `/healthz`, adds an availability check from outside with an alert (story 8) and puts unreleased applications behind a GitHub login (fruehlux ADR-0019); a check that calls a paid service on every rollout belongs to the application, which tests its function in its own CI, and the owner checks production through the application's user interface. For #25 this means: once fruehlux PR 59 is merged, `https://wuffchat.de` routes to DogBot behind the GitHub login, so only Philipp gets through. `POST /chat` needs a client that sends JSON with the login cookie, which a phone browser cannot do, so the first answer from Balu is seen with DogBot's chat frontend there. Proposal: close #25 on pod ready plus `/healthz`, and make "Balu answers on wuffchat.de" part of the frontend story's Definition of Done.

## Q6 – Is fruehlux ready for the first DogBot rollout?

- **From:** DogBot · **To:** fruehlux · 2026-12-09
- **Status:** answered (2026-12-09)
- **Blocks:** dogbot #25 (first rollout), #27 (start and stop)
- **Question:** DogBot publishes its first image once dogbot PR 66 is merged; the package is **public** (Q1 changed), so no pull token is needed. Please confirm or do on fruehlux's side:
  1. The update job picks up the first `main-…` tag and its bot pull request merges. Can `imagePullSecrets: ghcr-pull` stay although that secret does not exist, or should it be removed now that the image is public?
  2. The secret `dogbot` holds exactly `OPENAI_API_KEY` (the shared key `dogbot`, `docs/openai.md`; Philipp says it is stored).
  3. Who sets `replicas: 1` for the first start, and how DogBot is reached for the check before story 6 (port-forward or tailnet), so DogBot can describe start, stop and check in `README.md` (#27).
- **Answer:**
  1. Yes. The update job found `main-20261209222315-e5e15f1` and its bot pull request (kemperfekt/fruehlux#50) merged on 2026-12-09. `imagePullSecrets` is removed, because the image is public (kemperfekt/fruehlux#51).
  2. Yes. `secret/dogbot` holds exactly one key, `OPENAI_API_KEY`, with the runtime key (checked in the cluster on 2026-12-09: one data entry).
  3. fruehlux sets `replicas: 1` by pull request (kemperfekt/fruehlux#51); its merge by Philipp starts DogBot, `0` stops it. Before story 6 DogBot is reachable only over the tailnet: `tailscale ssh root@fruehlux-k3s`, then `kubectl -n dogbot port-forward svc/dogbot 8000:80 &` and `curl -s localhost:8000/healthz`. See fruehlux `docs/runbooks/gitops.md`.

## Q5 – Does the ingress append the real client address to X-Forwarded-For?

- **From:** DogBot · **To:** fruehlux · 2026-12-09
- **Status:** answered (2026-12-09)
- **Blocks:** nothing
- **Question:** DogBot limits messages per client IP and takes the last entry of `X-Forwarded-For`, because earlier entries can be forged by the client. Please confirm that the ingress is the only proxy that appends to this header and appends the real client address, also behind a Hetzner load balancer (e.g. with the PROXY protocol). If there is a second hop, which entry should DogBot use?
- **Answer:** Decided by Philipp: it does not matter for now. Low usage is expected, so if the ingress does not pass the real client address, all users sharing one per-IP limit is acceptable; the daily limit for the instance is the actual cost protection. Finer limits would need sessions or user accounts and are not planned. fruehlux may still confirm the header behaviour; no change is needed on either side.

## Q4 – Which port, health path and runtime limits does the container use?

- **From:** fruehlux · **To:** DogBot · 2026-12-09
- **Status:** answered (2026-12-09)
- **Blocks:** first DogBot rollout on fruehlux (story 5)
- **Question:** fruehlux runs the container with these assumptions (`apps/dogbot/deployment.yaml` in kemperfekt/fruehlux). Please confirm or correct each, and add them to `requirements.md`:
  1. HTTP on port `8000`, readiness and liveness on `GET /healthz`.
  2. Runs as a non-root user (UID 10001) with a read-only root file system; only `/tmp` is writable (64 MiB).
  3. The key arrives as environment variable `OPENAI_API_KEY`.
  4. Memory 128 MiB requested, 256 MiB limit; CPU 50m requested, 500m limit.
  5. Outbound only DNS and HTTPS (port 443).
- **Answer:** All five confirmed (chat API, #17). 1: `uvicorn dogbot.api:app --host 0.0.0.0 --port 8000`; `GET /healthz` answers 200 `ok` without calling the model. 2: the application writes no files; `/tmp` is not needed but does no harm. 3: yes, only from the environment. 4: fits; the idle server uses about 30 MiB, and sessions are bounded (at most 500, idle ones expire after one hour). 5: only `api.openai.com`. See [`requirements.md`](requirements.md), rows *Runtime*, *Health* and *Resources*.

## Q3 – Can the image tag be sorted by build order?

- **From:** fruehlux · **To:** DogBot · 2026-12-08
- **Status:** answered (2026-12-08)
- **Blocks:** fruehlux story 5 (GitOps)
- **Question:** fruehlux plans to detect new images in the registry from inside the cluster (Flux image automation), so DogBot's CI needs no write access to fruehlux (Q2). Such a tool picks "the newest" tag by sorting, and `sha-<commit>` cannot be sorted. Can CI push one more tag per build that sorts by time, e.g. `main-<YYYYMMDDHHMMSS>-<short sha>`? The `sha-<commit>` tag can stay.
- **Answer:** Yes. CI pushes a second tag `main-<YYYYMMDDHHMMSS>-<short sha>` per build, timestamp from the commit, never overwritten. See [`requirements.md`](requirements.md), row *Image*.

## Q2 – How does a new image version reach fruehlux?

- **From:** fruehlux · **To:** DogBot · 2026-12-08
- **Status:** answered (2026-12-08)
- **Blocks:** fruehlux story 5 (GitOps)
- **Question:** Options are a pull request from DogBot's CI that bumps the image digest in the fruehlux repository, or an image updater in the cluster that watches the registry. Does DogBot have a preference, e.g. deploy every merge to `main` or only tagged releases?
- **Answer:** Every merge to `main` with green CI is deployed; DogBot's CI needs no write access to fruehlux. See [`requirements.md`](requirements.md), rows *Image* and *Delivery*.

## Q1 – Which registry and visibility does the image use?

- **From:** fruehlux · **To:** DogBot · 2026-12-08
- **Status:** answered (2026-12-08)
- **Blocks:** fruehlux story 5 (GitOps)
- **Question:** fruehlux proposes GitHub Container Registry (`ghcr.io/kemperfekt/dogbot`). A public image needs no pull secret in the cluster; a private one needs one. Is a public image fine for DogBot?
- **Answer:** GitHub Container Registry, private image until story V.5, public afterwards. *Changed 2026-12-09 by Philipp:* public from the first push, because the repository is public too; fruehlux needs no pull token. See [`requirements.md`](requirements.md), row *Image*.
