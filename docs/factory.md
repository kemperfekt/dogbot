# Shared building blocks

DogBot shares some building blocks with other projects by the same author, [fruehlux](https://github.com/kemperfekt/fruehlux) and [Klarflux](https://github.com/kemperfekt/klarflux). This list records where each one comes from and whether it still matches its origin; the rules are in [fruehlux ADR-0012](https://github.com/kemperfekt/fruehlux/blob/main/content/adr/0012-shared-building-blocks.md). Check it before changing a building block listed here, and update it in the same pull request.

**Status:** *same* (identical to the origin), *adapted* (same principle, project-specific content), *diverging* (deliberately different).

| Building block | Files | Origin | Status | Reason for deviation |
| --- | --- | --- | --- | --- |
| No tool attribution, commit identity | `CLAUDE.md` (rules), `.claude/settings.json` | Klarflux | same | – |
| Commit hygiene check | `tools/check_commit_hygiene.py`, `tests/test_commit_hygiene.py` | Klarflux | same | Taken from fruehlux. |
| Removal of tool attribution | `tools/strip_attribution.py`, `tests/test_strip_attribution.py`, `.github/workflows/strip-attribution.yml` | Klarflux | adapted | Taken from fruehlux, which also removes the leading "requested by" header. |
| Commit hygiene CI job | `.github/workflows/ci.yml`, job *Commit hygiene* | Klarflux | adapted | Hardened as in fruehlux; a push that opens a branch checks only its newest commit, because older history carries attribution trailers. |
| Pull request title check | `tools/check_pr_title.py`, `tests/test_pr_title.py`, CI job *Commit hygiene* | Klarflux | same | – |
| Workflow, Definition of Ready and Definition of Done | `CONTRIBUTING.md`, `.github/pull_request_template.md` | Klarflux | adapted | Philipp merges every pull request; Done includes an evaluation report for changes to prompt, knowledge or model (ADR-005); no changelog or versioning. |
| Single check entry point | `tools/check.sh` | fruehlux | adapted | Runs ruff, pytest and commit hygiene instead of the Terraform checks. |
| Local hooks | `.pre-commit-config.yaml` | Klarflux | adapted | As in fruehlux: hooks call `tools/check.sh` instead of single tools; no personal data scan. |
| Secret scan | `.github/workflows/ci.yml`, job *Secret scan* | Klarflux | adapted | gitleaks without the personal data denylist; DogBot handles no personal data in the repository. |
| Dependency updates | `.github/dependabot.yml` | Klarflux | same | uv and GitHub Actions, as in Klarflux. |
| Branch protection | – | Klarflux | diverging | Not available for a private repository on the free plan; CI and Philipp's review are the control until the repository is public. |
