# Disposable story: native workflow probe

Status: draft; owner review of the linked issue is required before `approved-for-build` is applied.

As the software factory owner, I want a harmless documentation change made through the native issue-to-PR workflow, so I can inspect the branch, draft PR, CI result, and separate review without changing application behavior.

## Acceptance criteria

1. Add `docs/workflow-probe.md` with the heading `# Workflow probe` and the sentence `This is a disposable software factory workflow probe.`
2. Change no other file. In particular, preserve `greeting.py`, `tests/`, and the draft greeting story.
3. Run `python -m unittest discover -s tests -v` and record the result. GitHub Actions must report a passing `Tests / test` check on the exact PR head commit.
4. Open a draft PR linked to the issue. Report the commit SHA and map each acceptance criterion to the diff and CI evidence.
5. Leave the PR draft for a separate reviewer. Do not merge it.

The probe is disposable; it is not approval to implement `stories/first-story-draft.md`.
