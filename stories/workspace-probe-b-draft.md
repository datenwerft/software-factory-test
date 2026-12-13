# Disposable story: unique author checkout B

Status: draft for owner approval through its linked GitHub issue.

As the software factory owner, I want a harmless second documentation change through the isolated author workflow, so its checkout can be compared with the first without shared-path cleanup.

## Acceptance criteria

1. Add only `docs/workspace-probe-b.md` with the heading `# Workspace probe B` and the sentence `This is the second disposable workspace probe.`
2. Preserve `greeting.py`, `tests/`, and all other stories and documents.
3. Run `python -m unittest discover -s tests -v`; require a passing GitHub Actions `test` check on the exact PR head commit.
4. Open a draft PR linked to the issue, report the base and head SHAs, and map the criteria to its diff and CI evidence.
5. Leave the PR draft and unmerged for a separate reviewer. Do not implement the greeting story.
