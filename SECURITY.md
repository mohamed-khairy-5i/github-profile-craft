# Security

This repository is skill text plus one optional lint script. It runs no service,
collects nothing, and ships no credentials. This page states what the skill will
and will not do, what is actually in the package, and how to review it before
you let an agent use it.

## What the skill will never do

These are boundaries in the instructions, not sandbox guarantees. Your agent's
own permissions are the real limit, so check them too.

- Change a live GitHub profile, bio, pinned repositories, repository About text,
  topics, or visibility without the owner seeing the exact proposed change first.
- Flip a repository from private to public, or make a skill repository public as
  a side effect of a profile request.
- Publish, post, or send anything on the owner's behalf. Drafts stay drafts.
- Invent users, clients, employers, titles, test results, benchmarks,
  testimonials, or traffic numbers.
- Buy stars, follows, or engagement, or run follow/unfollow tactics.
- Ask for an access token, password, or other secret in a prompt or chat.
- Copy private repository content, private contact details, client names, or
  private metrics into public profile copy without explicit permission.
- Install tracking widgets, analytics pixels, or third-party embeds into a
  profile README.

## What is in the package

- Markdown files: `SKILL.md`, `README.md`, the `references/` files, the `tests/`
  records, and this page.
- SVG images in `assets/`, drawn for this repository.
- One Python script, `scripts/check_package.py`, and its tests. It uses only the
  standard library: no third-party packages, no network calls, no subprocess
  calls, no file writes. It reads two files in the directory you name and prints
  JSON.
- No install hooks, no `postinstall`, no build step, no package manifest that
  would execute code on install. The skill is copied as a folder.

The skill instructs an agent to read public GitHub pages or use the GitHub access
it already has. That traffic is your agent's, under your account and your
provider's policy, not this repository's.

## Review it in ten minutes

1. Read `SKILL.md`. The delivery contract, the evidence levels, and the approval
   boundary are in sections 1 to 6. If the agent you use cannot read the whole
   file, the skill does not fit that agent.
2. Read `scripts/check_package.py`. It is about 80 lines and has no imports
   beyond `argparse`, `json`, `pathlib`, `re`, and `sys`.
3. Run the tests on a copy you control:

   ```sh
   python -m unittest discover -s tests -p "test_*.py"
   ```

4. Run the lint against a folder you made, then against a path that does not
   exist. The second run should exit 2 with a path error, not report a missing
   package.
5. Skim `references/` for claims. Every material claim in the skill is meant to
   be traceable to `references/RESEARCH.md` or to a GitHub or Agent Skills
   documentation link. Treat anything you cannot trace as unverified.
6. Check what the skill asks the agent to do to a live account. Section 6 is the
   only place that touches a real profile, and it requires the owner's approval
   of the exact text first.

## Pinning a version

There is no tagged release yet, so there is nothing to pin to by tag. Until one
exists, clone and pin a full commit SHA rather than tracking `main`:

```sh
git clone https://github.com/mohamed-khairy-5i/github-profile-craft.git
cd github-profile-craft
git checkout <full-commit-sha>
git rev-parse HEAD   # confirm you are on the commit you meant
```

When a tag exists, pin the tag instead of a branch head, and record the tag and
the commit it points to. A branch head moves; a tag or a SHA does not. If your
agent's skill directory is shared or automated, re-read `SKILL.md` after any
update you did not pin deliberately.

## Reporting a problem

- For a defect in the skill text, the lint script, or the docs, open an issue
  with the bug report template. Include the version or commit, the agent you
  used, and the exact command or prompt.
- For a vulnerability, use this repository's Security tab and report it
  privately there, if GitHub offers that option for this repository. Do not open
  a public issue with working exploit details.
- Do not paste access tokens, private repository content, or another person's
  personal data into an issue.

## Limits of this page

No third-party security audit has been performed. This page describes the
package and the intended boundaries; it is not a certification. The script's
behaviour is checked by the tests in `tests/test_check_package.py`, and the
executed checks are recorded in `tests/TEST-RESULTS.md`.
