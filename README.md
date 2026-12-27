# GitHub Profile Craft

<picture>
  <source media="(max-width: 600px)" srcset="assets/BANNER-MOBILE.svg">
  <img alt="GitHub Profile Craft: real work, clear profile" src="assets/BANNER.svg">
</picture>

## Make the work memorable. Then make the profile look like it.

A portable Agent Skill for turning a scattered GitHub presence into a clear,
evidence-backed showcase. Not another wall of badges. Not a star generator.

**Input:** a GitHub username or supplied project evidence.

**Output:** a finished profile README, a concise bio, a reasoned pin order,
project descriptions/topics, an evidence ledger, and a verification checklist.
Nothing changes on the actual profile until the owner approves.

<picture>
  <source media="(max-width: 600px)" srcset="assets/DEMO-MOBILE.svg">
  <img alt="Illustrative synthetic before and after, with specific project behavior and a useful next step" src="assets/DEMO.svg">
</picture>

Illustration, not a recorded model run. [Research and comparison](references/RESEARCH.md) ·
[Executed checks and limits](tests/TEST-RESULTS.md) · [Trial and adoption plan](references/ADOPTION.md)

## Use it

Give the folder to an agent that supports the open `SKILL.md` format and say:

> Improve my GitHub profile. Lead with what makes my real work distinctive.
> Produce the finished files for review; do not change my live profile yet.

Or in Arabic:

> ظبط بروفايلي وخلي الشغل الحقيقي هو اللي يشد الناس. طلّعلي نسخة كاملة
> أراجعها، مش شوية نصايح وبادچات. متعدّلش البروفايل قبل ما أوافق.

### Install

```sh
git clone https://github.com/mohamed-khairy-5i/github-profile-craft.git
```


Clone this repository, then place the **whole folder**, including the supporting Markdown files and optional lint script, in your agent's documented skills directory. Keep the folder
name `github-profile-craft`. No package installation or API key is required by
the skill itself. Your agent needs its own GitHub reading capability.

This repository is public and MIT-licensed. Clone it or download a local copy.
Do not paste access tokens into prompts. Installation paths and support vary
by agent version; use that agent's current documentation rather than assuming
one universal path.

## Name

GitHub Profile Craft turns proof from real repositories into a clear, distinctive profile.
Previously named RepoProofloom and, earlier, GitHub Profile Tuner. Same Skill, examples and tests.

## What changed in v2.3

- A second script, `scripts/verify_profile.py`, checks the package structure:
  relative links and images must resolve inside the package, images must carry
  alt text, risky phrases are reported as unverified claims, third-party widgets
  are counted and checked against the plan, and every evidence-ledger row needs
  `observed`, `owner-stated` or `unverified`.
- The quality gate in `SKILL.md` runs it next to the existing lint.
- The worked example's ledger row about the map project's Arabic/English UI now
  carries its evidence level: the language toggle and RTL direction are visible
  in the driver source.
- 71 tests: the 21 existing lint tests plus 50 for the verifier.

## What changed in v2.2

- Platform mechanics come first: the repository name, public visibility, root
  README, default branch, managed accounts, and the pre-2020 share step. A
  package that never renders is not a result. See [references/PLATFORM.md](references/PLATFORM.md).
- The current profile is scored on six checks before anything is rewritten, so
  the plan can show a real before and after instead of an opinion.
- Widgets have a policy instead of a blanket warning: none by default, at most
  one if the owner asks, with the third-party request and the maintenance cost
  stated.
- Verification is a checklist with a command and an expected result per step,
  including the branch check that catches a silently broken hero image.
- The worked example now carries a dated proof record and its rubric score,
  including what was not re-checked.
- The lint rejects an unusable directory argument with exit code 2 instead of
  reporting a missing package.

## What changed in v2.1

- Narrow requests stay narrow. A bio-only request does not force a full redesign.
- Local evidence snapshots work without invented live URLs.
- Examples and evaluations load only when needed.
- Optional Python lint checks completeness and common Markdown mistakes. It does
  not verify facts, links, rendering, approval or model quality.
- Public-source comparison, a reproducible fixture and an adoption plan make
  limitations visible rather than claiming universal superiority.

## Earlier v2 changes

| Before | Now |
|---|---|
| An audit and a presentation archetype | Finished README plus profile package |
| Generic style choices | One angle derived from the builder's actual work |
| Repository marketing repeated as fact | Observed, owner-stated, unverified evidence separated |
| Optional polish | First-screen, mobile, accessibility and link checks |
| No test fixtures | Six acceptance scenarios and a worked dry run |

[Read the worked example](references/EXAMPLE.md) to see the level of specificity.
[Read the evaluation cases](references/EVALS.md) to test an agent's output.

## What it will not do

- Invent users, clients, titles, test results, benchmarks, or testimonials.
- Promise stars, reach, search ranking, or hiring outcomes.
- Publish private information or change your profile without approval.
- Install tracking widgets, buy engagement, or send unsolicited launch posts.

The output is a draft package. A profile preview is not a deployed profile.
See tests/TEST-RESULTS.md for executed checks. Passing lint or a small fixture is not
cross-agent certification or evidence of star growth.

## Repository structure

The root stays small. `SKILL.md` is the entry point; keep the complete folder
when installing so its relative references and optional script remain available.

```text
github-profile-craft/
├── SKILL.md                  # Agent workflow and output contract
├── README.md                 # Overview, installation and checks
├── LICENSE                   # MIT
├── SECURITY.md               # Boundaries, what ships, how to review, pinning
├── CONTRIBUTING.md           # Rubric, asset and claim rules for changes
├── .github/
│   └── ISSUE_TEMPLATE/       # Bug report and consent-based showcase forms
├── references/               # Supporting guidance, loaded when needed
│   ├── PLATFORM.md            # Repo mechanics, widgets, verification checklist
│   ├── EXAMPLE.md             # Worked profile package plus proof record
│   ├── EVALS.md               # Acceptance cases and scoring
│   ├── RESEARCH.md            # Sources and design decisions
│   └── ADOPTION.md            # Trial prompts and adoption plan
├── scripts/
│   ├── check_package.py       # Dependency-free output lint
│   └── verify_profile.py      # Links, alt text, claims, widgets, evidence ledger
├── tests/
│   ├── test_check_package.py  # Lint regression tests, not model tests
│   ├── test_verify_profile.py # Verifier regression tests
│   ├── fixtures/verify/clean/ # Small package the verifier should pass
│   ├── TEST-FIXTURE.md        # Fixed synthetic input
│   ├── TEST-OUTPUTS.md        # Preserved returned artifacts
│   └── TEST-RESULTS.md        # Executed checks and their limits
└── assets/
    ├── LOGO.svg               # Original document-and-proof mark
    ├── BANNER.svg             # Matching repository banner
    ├── BANNER-MOBILE.svg      # Readable narrow-screen banner
    ├── DEMO.svg               # Editable illustration, not a recorded run
    └── DEMO-MOBILE.svg        # Narrow illustration
```

## Optional checks

From the skill directory:

```sh
python -m unittest discover -s tests -p "test_*.py"
python scripts/check_package.py /path/to/generated-output
python scripts/verify_profile.py /path/to/generated-output
```

`check_package.py` checks that both deliverables exist, are not empty, carry no
placeholder markers, and have no unclosed fenced block.

`verify_profile.py` checks the structure a reader would hit next, offline:

| Check | Reported as |
|---|---|
| Both files present, named `PROFILE-README.md` and `PROFILE-PLAN.md`, readable UTF-8 | error |
| Every relative link and image resolves to a file inside the package | error |
| Every image has alt text, in Markdown and in `<img>` tags | error |
| Frontmatter parses, with no duplicate keys, when a file opens with `---` | error |
| The plan has an evidence ledger and every row carries `observed`, `owner-stated` or `unverified` | error |
| Risky phrases: "production-ready", "100% accurate", user or download counts, "guaranteed", "best in class", "world-class", "industry-leading", "battle-tested", "zero-cost", "enterprise-grade" | warning |
| More than one third-party widget, or a widget the plan never names with a reason | warning |

Exit codes: `0` no findings, `1` findings, `2` the directory argument is
unusable. A warning still exits 1, because it is something a person has to
confirm rather than noise to scroll past. Add `--json` for a machine-readable
result.

Neither script checks facts, rendering, approval or quality. A clean run means
the package is structurally sound, not that its claims are true. The first
command above tests both scripts; it does not run a model, validate a biography
or measure reach.
Before you let an agent use the skill, [SECURITY.md](SECURITY.md) lists what it
will not do, what is actually in the package, and how to pin a version.
Changes follow [CONTRIBUTING.md](CONTRIBUTING.md).

## Sources and credit

Built against the [Agent Skills specification](https://agentskills.io/specification)
and [skill-authoring guidance](https://agentskills.io/skill-creation/best-practices).
Profile mechanics follow [GitHub's own documentation](https://docs.github.com/en/account-and-profile/how-tos/setting-up-and-managing-your-github-profile/customizing-your-profile/managing-your-profile-readme).
The earlier version drew presentation inspiration from
[boffti/github-profile-readme](https://github.com/boffti/github-profile-readme).
No third-party benchmark claims are implied by this skill.

## License

MIT
