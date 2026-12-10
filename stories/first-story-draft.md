# Draft story: greeting for an empty name

Status: draft; human approval required before implementation.

As a caller of `greet`, I want an empty or whitespace-only name to produce a useful generic greeting, so I do not display a blank name.

Acceptance criteria:

1. `greet("")` returns `"Hello!"`.
2. `greet("   ")` returns `"Hello!"`.
3. Existing named greetings remain unchanged, including `greet("Ada") == "Hello, Ada!"`.
4. Automated tests cover these observable behaviors and pass in a separate CI run on the pull request commit.

Implementation and test evidence should be included in a PR linked to the approved story. An independent reviewer should inspect the diff and report findings.
