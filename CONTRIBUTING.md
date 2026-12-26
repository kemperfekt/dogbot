# Contributing

This document describes how work flows from an idea to a merged change in DogBot V3. It applies to human and AI-assisted contributions alike. The fixed decisions are the guardrails in [`CLAUDE.md`](CLAUDE.md) and the ADRs in [`docs/adr/`](docs/adr/).

## Workflow overview

1. **Backlog:** Work is planned as GitHub issues with labels `epic-0` to `epic-6`. Each issue has a Definition of Done.
2. **Ready:** An issue is picked up only when it meets the Definition of Ready.
3. **Branch:** Create a short-lived branch from `main`, named `feat/…`, `fix/…`, `docs/…` or `chore/…`.
4. **Pull request:** Open a pull request that references the issue (`Closes #12`) and fills in the [template](.github/pull_request_template.md), including the lines on shared building blocks and quality goals ([`docs/quality.md`](docs/quality.md)) and the section "Risks and side effects".
5. **Merge:** Philipp reviews and merges with a squash merge once CI is green. `main` is always in a working state.

## Definition of Ready

An issue is ready when:

- [ ] Its outcome and Definition of Done are clear and testable.
- [ ] It is small enough for one pull request, or split into steps that each leave `main` working.
- [ ] Dependencies on other issues, and on fruehlux (see [`docs/deployment/`](docs/deployment/)), are known.
- [ ] Open questions that would change the solution are answered.
- [ ] New running costs are named and accepted by Philipp.
- [ ] Decisions it needs are recorded as approved ADRs; a spike has a fixed time box.

## Definition of Done

A change is done when:

- [ ] The issue's Definition of Done is met.
- [ ] Tests cover the change; tests that call the model are kept separate from unit tests.
- [ ] All CI checks are green.
- [ ] Changes to prompt, knowledge or model come with an evaluation report on the test set (ADR-005).
- [ ] No keys, personal data or work leftovers (logs, coverage files, debug scripts) are committed.
- [ ] Significant decisions are recorded as an ADR; a spike ends with an ADR.
- [ ] README and affected docs are updated; [`docs/factory.md`](docs/factory.md) is updated if a shared building block changed.
- [ ] Philipp has approved prompts, README changes and anything that changes a guardrail.

## Local development

Requirements: [uv](https://docs.astral.sh/uv/), which installs the required Python version itself.

```
uv sync          # install dependencies into .venv
tools/check.sh   # run the same checks as CI: ruff, pytest, file size, action pins,
                 # dependency scan, commit hygiene
uv run ruff format .   # format
```

Install the local hooks once per clone; they run `tools/check.sh` before every commit and check the commit message:

```
uvx pre-commit install
uvx pre-commit run --all-files
```

CI is the binding control. Local hooks are an early warning only; in cloud sessions they usually do not run. Secret scanning (gitleaks) runs in CI only. The dependency scan needs Trivy; install it pinned and checksum-verified with `tools/install_tools.sh` (without it, the scan is skipped locally).

## Supply chain and erosion checks

- **Dependencies:** Trivy scans `uv.lock`, including development dependencies, and fails on known high or critical vulnerabilities. Trivy's version and checksum are pinned in `tools/tool-versions.env`.
- **GitHub Actions:** third-party actions are referenced by full commit SHA with the version as a comment (`uses: owner/action@<sha> # v1.2.3`); `tools/check_action_pins.py` fails otherwise. Workflows declare minimal `permissions` and check out without persisted credentials.
- **Dependabot** opens one grouped pull request per ecosystem (uv, GitHub Actions) each week; Philipp merges it once CI is green.
- **File size:** source files stay within 300 lines. An exception goes into `tools/file-size-exceptions.txt` with a reason.

## Commit identity and hygiene

All commits use the anonymous GitHub identity of the repository owner:

```
git config user.name  "attentionmatters-dev"
git config user.email "206081446+attentionmatters-dev@users.noreply.github.com"
```

Commits, pull requests and issues contain no tool attribution (no co-author trailers, "generated with" footers or session links). The CI job *Commit hygiene* enforces this for every commit, together with anonymous author and committer addresses. Tools are named once, in the README. The workflow *Strip tool attribution* removes footers that development environments append to issue, pull request and comment texts; to clean all existing texts, run it manually (*Actions → Strip tool attribution → Run workflow*).

## Commit messages and pull request titles

We use [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<optional scope>): <description>

[optional body]

[optional footer, e.g. Closes #12]
```

Common types: `feat`, `fix`, `docs`, `test`, `refactor`, `chore`, `ci`, `build`. Pull request titles follow the same format, because they become the commit on `main`; CI checks them. Commit messages are written in English.

## Architecture decisions

Decisions are recorded in [`docs/adr/`](docs/adr/) as `ADR-NNN-short-title.md`. Accepted ADRs are never edited; they are superseded.
