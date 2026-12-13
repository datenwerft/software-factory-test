# Factory test repository

This is a deliberately small Python repository for proving the story-to-PR workflow. It has no external dependencies.

Run `python3 -m unittest discover -s tests -v` to check the baseline.

Pull requests to `main` run the same test suite in GitHub Actions on Python 3.13. The `Tests / test` check runs against the pull request's head commit and is independent of any checks performed by a coding agent.

`stories/first-story-draft.md` is a candidate BMad story. It is **not approved** and must not trigger an agent run until the owner reviews its acceptance criteria and applies the agreed approval signal.
