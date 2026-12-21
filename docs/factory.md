# Shared building blocks

DogBot uses the shared building blocks of the software factory. Since 2026-12-20 the factory lives in the private umbrella repository Attention-Matters (its ADR-0001 supersedes [fruehlux ADR-0012](https://github.com/kemperfekt/fruehlux/blob/main/docs/architecture/adr/0012-shared-building-blocks.md)); the scripts and their tests keep their reference implementation in [fruehlux](https://github.com/kemperfekt/fruehlux). This list records where each building block comes from and whether it still matches its origin. Check it before changing a building block listed here, and update it in the same pull request.

**Status:** *same* (identical to the origin), *adapted* (same principle, project-specific content), *diverging* (deliberately different).

| Building block | Files | Origin | Status | Reason for deviation |
| --- | --- | --- | --- | --- |
| No tool attribution, commit identity | `CLAUDE.md` (rules), `.claude/settings.json` | Klarflux | same | – |
| Commit hygiene check | `tools/check_commit_hygiene.py`, `tests/test_commit_hygiene.py` | Klarflux | same | Taken from fruehlux. |
| Public write guard (no open weaknesses in public places) | `CLAUDE.md` (guardrail 10), `SECURITY.md`, `tools/public_write_guard.py`, `tests/test_public_write_guard.py`, `.claude/settings.json` (hook) | fruehlux | same | – |
| Removal of tool attribution | `tools/strip_attribution.py`, `tests/test_strip_attribution.py`, `.github/workflows/strip-attribution.yml` | Klarflux | adapted | Taken from fruehlux, which also removes the leading "requested by" header. |
| Commit hygiene CI job | `.github/workflows/ci.yml`, job *Commit hygiene* | Klarflux | adapted | Hardened as in fruehlux; a push that opens a branch, or a force push whose old head is no longer in the repository, checks only its newest commit, because older history carries attribution trailers. The force-push case is new in DogBot; to flow back to fruehlux. |
| Pull request title check | `tools/check_pr_title.py`, `tests/test_pr_title.py`, CI job *Commit hygiene* | Klarflux | same | – |
| Workflow, Definition of Ready and Definition of Done | `CONTRIBUTING.md`, `.github/pull_request_template.md` | Klarflux | adapted | Philipp merges every pull request; Done includes an evaluation report for changes to prompt, knowledge or model (ADR-005); no changelog or versioning. |
| Single check entry point | `tools/check.sh` | fruehlux | adapted | Runs ruff, pytest and commit hygiene instead of the Terraform checks. |
| Local hooks | `.pre-commit-config.yaml` | Klarflux | adapted | As in fruehlux: hooks call `tools/check.sh` instead of single tools; no personal data scan. |
| Secret scan | `.github/workflows/ci.yml`, job *Secret scan* | Klarflux | adapted | gitleaks without the personal data denylist; DogBot handles no personal data in the repository. |
| Dependency updates | `.github/dependabot.yml` | Klarflux | adapted | uv, GitHub Actions and the Docker base image; grouped weekly per ecosystem (fruehlux ADR-0016 §3.4). No automatic merge: Philipp merges every pull request. |
| Pinned, checksum-verified check tools | `tools/install_tools.sh`, `tools/tool-versions.env` | fruehlux | adapted | Trivy only; same version and checksum as fruehlux. |
| Dependency vulnerability scan | `tools/check_dependency_scan.py`, `tests/test_dependency_scan.py`, `tools/check.sh` | fruehlux ADR-0016 §3.2 | adapted | Trivy scans `uv.lock` including development dependencies; high and critical findings fail. Skipped locally without Trivy. |
| Actions pinned to commit SHAs | `.github/workflows/*.yml`, `tools/check_action_pins.py`, `tests/test_action_pins.py` | fruehlux ADR-0016 §3.2 | – | New in DogBot: a check enforces the pins. Candidate for Klarflux. |
| File-size check | `tools/check_file_size.py`, `tools/file-size-exceptions.txt`, `tests/test_file_size.py` | Klarflux D1, fruehlux ADR-0016 §3.3 | – | New in DogBot as a check (Klarflux has the rule as a warning sign). Candidate for Klarflux. |
| Import rule for architecture boundaries | `tools/check_imports.py`, `tests/test_check_imports.py`, `tools/check.sh` | fruehlux ADR-0016 §3.3 | adapted | Enforces ADR-002: `app/dogbot` and the runtime dependencies may use only the standard library and approved packages (OpenAI SDK, Starlette and uvicorn for the chat API); agent and state-machine libraries fail by name. |
| Quality goals | `docs/quality.md`, `.github/pull_request_template.md` | fruehlux ADR-0016 §3.1 | adapted | DogBot's own goals; latency and cost thresholds are proposals until the model comparison (#20). |
| Evaluation cost (smoke set, full set) | `evaluation/run.py`, `.github/workflows/evaluation.yml` | fruehlux ADR-0016 §3.5 | adapted | Smoke set (8 scenarios, also weekly on a schedule) on pull requests that change prompt, knowledge or model (path filter) or carry the label `evaluate`; full set on demand. Score gate (#21): the job fails when the pooled score of all runs is below 85 % or an edge case S17 to S19 is missed in any run. |
| Session economy | `CLAUDE.md` (working rules) | Klarflux "Keeping sessions small", fruehlux ADR-0016 §3.4 | adapted | Short form in `CLAUDE.md`, approved by Philipp in #43; a review session only for raised risks or guardrail changes, since Philipp merges every pull request anyway. |
| Branch protection ruleset | `.github/rulesets/protect-main.json` | Klarflux | adapted | Taken from fruehlux; required checks are DogBot's CI jobs *Checks*, *Commit hygiene* and *Secret scan*, squash merge only. Replaces the *Main guard* alarm workflow (#43) since the repository is public. |
