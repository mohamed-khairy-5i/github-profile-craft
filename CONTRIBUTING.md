# Contributing

This repository is a skill that other people hand to an agent. A change that
looks small in the diff can change what an agent claims about a stranger's
career, so the bar is evidence, not polish.

## Ground rules

- No invented facts. No user counts, star counts, benchmarks, customer names, or
  "production-ready" claims without a source you can link and a date you checked.
- No marketing language. Describe behaviour and limits. If a sentence would look
  out of place in a manual, cut it.
- Every material claim about a tool, platform, or competing project carries a
  source URL and a checked date, or is marked unverified. A claim you could not
  confirm is written as unverified or left out.
- Documentation is English. Example profile copy may be Arabic or another
  language, because the skill is meant to respect the owner's language.
- Do not add a dependency, a build step, or a network call to the lint script.

## Changing SKILL.md

1. Say which of the eight rubric dimensions the change is meant to move:
   Positioning, Evidence, Project value, First screen, Visual restraint, Reuse
   readiness, Honesty, Approval safety.
2. Check the result against the rubric in `SKILL.md` section 5. The target is at
   least 13 of 16, and a zero in Evidence, Honesty, or Approval safety blocks the
   change regardless of the total.
3. Re-read any reference the change touches, and keep the links inside the
   skill valid. A relative link that no longer resolves is a defect.
4. Keep `SKILL.md` under the line budget recorded in `tests/TEST-RESULTS.md`.
   Detail belongs in `references/`, loaded when needed.
5. Keep the frontmatter to fields the Agent Skills specification defines:
   `name`, `description`, `license`, `compatibility`, `metadata`,
   `allowed-tools`. Keep `name` matching the directory name, and stay within the
   documented limits for `description` (1024 characters) and `compatibility`
   (500 characters).

## Changing an asset

- Every image needs alt text that describes what it shows, not what it is called.
- Check light and dark backgrounds, and a narrow width around 390 pixels as well
  as desktop.
- Do not draw fake interfaces, stars, testimonials, or benchmark charts. An
  illustration is labelled as an illustration, never as a recorded run.
- Keep the editable source for any asset you add.

## Changing the lint script

- Standard library only. No network, no subprocess, no writes outside the
  directory being linted.
- Add a regression test in `tests/test_check_package.py` for every behaviour
  change, and run the suite:

  ```sh
  python -m unittest discover -s tests -p "test_*.py"
  ```

- Keep the exit codes honest: 0 passed, 1 lint errors in the package, 2 the
  directory argument is unusable. A wrong path is not a missing package.
- Record what you actually ran, and what you did not run, in
  `tests/TEST-RESULTS.md` with a date. Do not describe a check you did not
  perform.

## Process

- Work on a branch and open a pull request. Do not push directly to `main`.
- One concern per pull request, so the diff can be reviewed against one claim.
- Do not add a release tag or change repository visibility as part of a pull
  request.
- By contributing you agree your work is licensed under the MIT license in
  `LICENSE`.
