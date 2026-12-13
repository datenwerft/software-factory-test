# Draft story: Native failure and recovery probe

Status: proposed; implementation requires explicit owner approval of the linked factory story and GitHub issue.

Add `docs/failure-recovery-probe.md` with heading `# Failure recovery probe` and the sentence `This is a disposable native gate recovery probe.` Change no other file. Run `python -m unittest discover -s tests -v` and open a draft PR linked to the approved issue.

The factory operator will deliberately add and revert a failing test commit on this disposable PR branch to observe the independent CI and reviewer gates. The author must not alter that temporary test. The final PR diff must contain only the probe document. Keep the PR unmerged for owner inspection.
