# Plan

## Angle

A visitor should remember one thing: this person makes risky shell operations
visible first. Assumption: the audience is developers who run scripts from
READMEs.

## Evidence ledger

| Claim | Evidence and level | Boundary |
|---|---|---|
| diffpeek prints a dry-run diff | `demo.md`, observed in this fixture | The demo is a fixture, not a recorded run |
| The tool is meant for shell scripts | Repository description, owner-stated | Not tested on Windows shells |

## Verification status

- Relative links and image: checked by `scripts/verify_profile.py`.
- Live repository pages: not checked; this fixture is synthetic.
