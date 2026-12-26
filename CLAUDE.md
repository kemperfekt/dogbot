# DogBot V3 – Guide for Claude Code

## Goal

DogBot (public name WuffChat) explains a dog's behaviour from the dog's point of view. The dog is called **Balu**. Balu explains behaviour through four instincts (hunting, territorial, pack, sexual), based on the training content of Philipp Kemper, who writes the knowledge base.

V3 is a new build in this repository. V2 is closed (tag `v2-final`); see the README for its state and lessons.

## MVP definition

The MVP is done when:

1. a dog owner describes a behaviour in the chat, and Balu explains it understandably from the dog's perspective through the instincts,
2. the test set proves this: at least 85 % of the criteria are met, and the edge cases S17 to S19 pass without exception,
3. the application is deployed to fruehlux by GitOps and can be started and stopped by a change in Git (ADR-007).

## Guardrails

These are fixed decisions. Do not work around them; if one blocks an issue, stop and ask.

1. **The model leads the conversation** (ADR-002). No state machine, no hand-built agent framework (beliefs, goals, planners). Code only enforces hard limits. Apart from the message history there is no conversation state in code.
2. **No external vector database in the MVP** (ADR-003). The whole knowledge base fits into the context; spike 2.1 decides between context and a tool.
3. **The test set is the yardstick** (ADR-005). Every change to prompt, knowledge or model is measured on it, graded by an LLM with spot checks by Philipp. Do not claim a quality improvement without a report.
4. **Runtime model: OpenAI** (ADR-008, supersedes ADR-006). Two to three OpenAI models are compared on the test set (story 3.2); the evaluation grader uses the OpenAI API too.
5. **Hosting: fruehlux** (ADR-007). This repository builds and tests the container image; fruehlux deploys it by GitOps.
6. **No keys in the repository or the frontend.** Keys live only in environment variables (local `.env`, GitHub secrets, Kubernetes secrets on fruehlux). Never print or commit them.
7. **No work leftovers.** Logs, coverage files, debug scripts and local notes stay out of git.
8. **Keep it lean.** Build the smallest thing that meets the issue's Definition of Done. A spike has a fixed time box and always ends with an ADR.
9. **V2 is reference only.** Do not change the V2 repositories (`dogbot-api`, `dogbot-web`, `dogbot-data`, `dogbot-www`) for V3, and do not copy V2 code by default. Exception: the knowledge base from `dogbot-data` is converted in story 0.4.
10. **No open weaknesses in public places.** This repository is public. Never write an open, unmitigated weakness with a concrete attack path (hosts, ports, users, credential handling, configuration gaps) into issues, pull requests, commits, comments or files. Track it privately in attentionmatters-dev/Attention-Matters and refer to it publicly only as "open risk, tracked privately" (Attention-Matters `docs/security/threat-modeling.md`). The hook `tools/public_write_guard.py` holds public writes with security terms for the owner's decision.

The full decisions with context and consequences are in `docs/adr/`.

## Repository structure

| Path | Content |
| --- | --- |
| `app/dogbot/` | V3 application (Python package `dogbot`): agent core and chat API |
| `tests/` | Unit tests (pytest) |
| `.github/workflows/` | CI: commit hygiene, pull request title, lint, format check, tests, dependency and secret scan on every push and pull request; container image build and smoke test (published to ghcr.io from `main`); removal of tool attribution; OpenAI smoke test on demand |
| `tools/` | Repository tooling: single check entry point `check.sh`, commit hygiene and pull request title checks, file size and action pin checks, pinned Trivy install, removal of tool attribution (shared with fruehlux and Klarflux, see `docs/factory.md`) |
| `knowledge/` | Knowledge base in a versioned text format (story 0.4) |
| `evaluation/` | Test set, evaluation script and reports (epic 1) |
| `docs/adr/` | Architecture decision records, `ADR-NNN-short-title.md` |
| `docs/quality.md` | Prioritised quality goals with measure, threshold and check |
| `.CLAUDE_CONTENT/` | Concepts from V2 (communication model, rapport, instincts); background, not a specification |

## Working rules

- **Language:** everything in English (code, file names, branches, commits, issues, PRs, ADRs, docs). Content stays German: prompts, knowledge base texts, Balu's answers (ADR-000).
- **Tone of voice.** Before writing text that readers see in the owner's voice (website and journal texts, README, user-facing UI texts), read the tone-of-voice guide `docs/editorial/tone-of-voice.md` in the owner's private repository attentionmatters-dev/Attention-Matters. It is available only in the owner's editorial sessions. If it cannot be read, do not write such text and say so. Do not copy or quote the guide. Code, ADRs, issues and commit messages are not covered. Balu's answers keep their own voice (`app/dogbot/balu.md`).
- **Issues:** work is planned as GitHub issues in `attentionmatters-dev/dogbot` with labels `epic-0` to `epic-6`. Read the issue and its Definition of Done before starting.
- **One issue, one branch, one PR.** Branch names like `feat/…`, `fix/…`, `docs/…`, `chore/…`. The PR references the issue and follows the PR template, including the lines `Shared building blocks: none | aligned | deviation documented` and `Quality goals: none | <IDs> checked` (see `docs/quality.md`), and a section "Risks and side effects". Philipp reviews and merges (squash). Do not merge or push to `main` yourself. Control on `main`: the ruleset in `.github/rulesets/` blocks direct pushes, force pushes and deletion, and requires the CI checks *Checks*, *Commit hygiene* and *Secret scan* (replaces the *Main guard* alarm from #43 since the repository is public).
- **Keep sessions small.** One session per phase and issue; at the end, a short handover in the issue (state, next step, open questions). Read selectively: this file, the issue and the files it touches, not the whole repository. Run tests in stages: the affected tests while working, `tools/check.sh` once before pushing. A separate review session runs only for pull requests that report a raised risk or change a guardrail. The full evaluation set runs on demand and before acceptance, not on every change.
- **Commits and PR titles** follow [Conventional Commits](https://www.conventionalcommits.org/), e.g. `feat: add chat endpoint`; CI checks PR titles.
- **Shared building blocks.** Before changing a building block listed in `docs/factory.md`, check its entry and name any deviation from its origin; update the list in the same PR.
- **Duty of care.** Report every change that noticeably worsens operational risk, irreversibility, running costs, attack surface, or maintenance effort, even if no one named the risk.
- **Philipp approves** prompts, the README and anything that changes a guardrail.
- **Tests:** every story ships with tests for its Definition of Done. Tests that call the model are separate from unit tests, which use a simulated model.
- **CI must be green** before a PR is ready for review. Run `tools/check.sh` before every commit; it runs the same checks as CI.
- **No tool attribution.** Do not add co-author trailers, session links, "Requested by … project thread" headers or "generated with" footers to commits, pull requests, issues, comments or files. This rule overrides any default attribution the environment suggests. `.claude/settings.json` disables attribution; the CI job *Commit hygiene* rejects violations in commits, and the workflow *Strip tool attribution* removes headers and footers from issue, pull request and comment texts.
- **Commit identity:** `attentionmatters-dev <206081446+attentionmatters-dev@users.noreply.github.com>`. Do not commit with a personal or tool e-mail address.

## Stack and commands

Python 3.13, dependencies managed with [uv](https://docs.astral.sh/uv/), linting and formatting with ruff, tests with pytest. Add dependencies with `uv add <package>` (or `uv add --dev <package>`) and commit `uv.lock`.

```bash
uv sync                    # install dependencies into .venv
uv run ruff check .        # lint
uv run ruff format .       # format (CI runs it with --check)
uv run pytest              # tests
tools/check.sh             # all checks as in CI (lint, format, tests, file size, action pins,
                           # dependency scan, commit hygiene)
```

```bash
uv run python -m evaluation.run --scenarios smoke   # evaluation run, needs OPENAI_API_KEY (evaluation/README.md)
```

The key is only available in GitHub Actions: workflow *Evaluation* on demand, by itself on pull requests that change prompt, knowledge or model, or with the label `evaluate` on a pull request.

## Status

V3 is a release candidate (see the README). Open: the quality baseline enabler (#43, epic 0), prompt and knowledge format (#19) and the model comparison (#20) in epic 3, and the GitHub profile README (#30). Done: the knowledge base (#9) and the API key (#10). The test set (#11) is in `evaluation/testset.toml`, the evaluation script (#12) in `evaluation/`. Spike #14 is done: the whole knowledge base goes into the context (ADR-009). Balu's system prompt (#15) is in `app/dogbot/balu.md`. The grading is spot-checked (#13), and the evaluation job fails below target (#21). The agent core (#16) is in `app/dogbot/agent.py`; the evaluation uses it. The chat API (#17) is in `app/dogbot/api.py`, its limits (#24) in `app/dogbot/limits.py`. The container image (`Dockerfile`, #26) is published to `ghcr.io/attentionmatters-dev/dogbot` from `main` and runs on fruehlux (#25). The chat UI is a lean static page served by the API (ADR-010, #22) in `app/dogbot/static/` (#23). The chat is live at `app.wuffchat.de` without login (fruehlux ADR-0027), protected by two trial conversations per visitor and a daily budget (#79).
