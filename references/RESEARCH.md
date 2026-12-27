# Research and design decisions

Checked 2026-11-21. Recommendation: keep a small, portable skill with evidence-first
copy, a complete draft package, and an optional offline lint step. Do not add a
large framework or claim a new category. Evidence-backed profile writing already
exists. The adoption bet is lower friction, Arabic-aware requests, inspectable
claims and a convincing output example, not exclusive invention.

## Compared approaches

| Approach | What the fetched source actually offers | Implication for this skill |
|---|---|---|
| boffti/github-profile-readme | Archetype selection, templates, optional widget builder, supporting references | Good breadth and presentation options. We choose a narrower text-first default; neither approach is universally better. |
| VincentXU0304/github-profile-builder | Reads local work, prefers code over stale docs, rejects padded profiles, delivers README and manual setup guide | A close competitor. Evidence-first positioning is NOT unique to this project. Our package adds explicit evidence levels, review gates and an executable lint tool, not proven superior writing. |
| jdevalk/skills github-profile | Audit, generated README, metadata and widget recommendations, verification | Audit plus complete output is already available. A finished README alone is not a differentiator. |
| birdcar github-profile plugin | Actual account research, generated README/assets and optional dynamic workflows; requires gh | Better fit when a user explicitly wants automation and dynamic widgets. This skill avoids that maintenance by default. |
| rahuldkjain/github-profile-readme-generator | Form-driven README generation with icon, stats and feed options | A lower-friction visual form may beat an agent for quick decoration. Our intended value is interpreting project evidence and writing useful copy. |

These are feature comparisons from fetched project documentation, not execution
benchmarks. We did not run these competitors, verify their survey claims, or
measure their user satisfaction. Popularity does not identify which design caused
adoption. No claim of best-in-market or guaranteed reach is justified.

## Survey 2026-12-27: what the other profile skills actually do

Read at the repository or file level on 2026-12-27, not executed. Star counts
below were visible on the repository page that day and are recorded only to
distinguish a small skill from a large project; they say nothing about quality.

| Project | What it is | What it does well | What is missing or different |
|---|---|---|---|
| [boffti/github-profile-readme](https://github.com/boffti/github-profile-readme) | Claude skill, 9 archetypes, templates, optional widget generator (13 stars) | Clearest platform mechanics of the set: repo naming, default branch, pre-2020 share flow, wrong-branch image 404s. Also explains when to wire a widget and when to skip it | Interview-first, so the person answers a form before seeing any draft. No evidence ledger, no before/after audit, no plan file, no lint. Its survey of 520 profiles is the author's claim, not something we verified |
| [jdevalk/skills github-profile](https://github.com/jdevalk/skills) | Skill that audits then rewrites, with `gh` recipes in AGENTS.md | A real audit before writing: README, metadata, pins, contributions, each scored out of 10 | Scores are opinion, not evidence levels. Recommends stats widgets and badges by default. "Storefront" framing, and no gate that blocks delivery |
| [onetechgroupll/github-profile-kit](https://github.com/onetechgroupll/github-profile-kit) | Skill plus a Python kit and a GitHub Action that rebuilds a profile every 30 minutes | The best consent rules we read: preview before publish, never overwrite an existing README without consent, validate before build | The output is generated from a config file, so the person's own words get less room. Requires Python 3.11, `gh`, and a running Action. Heavy for a one-time profile |
| [priotts/dotprofile-skill](https://github.com/priotts/dotprofile-skill) | Skill plus a script that reads repositories through the API and writes only provable facts, with an animated header | The strongest fact-grounding of the set: claims come from what the script could prove, and unknowns are left out | Output is a README and headers, not a reviewable plan. No evidence levels, no audit of the current profile, no lint |
| [mrbridgehq/github-profile-optimizer](https://github.com/mrbridgehq/github-profile-optimizer) | Skill that scores a profile and returns a rewrite plus a 7-day plan | Explicit score breakdown per area and a dated action plan the owner can follow | Conversion and marketing framing, subjective scores, no evidence ledger, and no separation between observed and owner-stated claims |
| [pekral/github-readme-generator](https://github.com/pekral/github-readme-generator) | Skill that writes a repository README from verified code, manifests and tests | Same evidence discipline applied to project READMEs rather than the profile | Adjacent, not a competitor for the profile package. Useful as a model for "no invented commands or claims" |
| [rahuldkjain/github-profile-readme-generator](https://github.com/rahuldkjain/github-profile-readme-generator) | Web form that assembles a README with icons, stats and feeds (24.5k stars) | Instant result for someone who already knows what to say | No interpretation of the person's work, and its defaults are decoration-first |
| [abhisheknaiidu/awesome-github-profile-readme](https://github.com/abhisheknaiidu/awesome-github-profile-readme) and [kautukkundan/Awesome-Profile-README-templates](https://github.com/kautukkundan/Awesome-Profile-README-templates) | Curated galleries of real profiles (32k and 11k stars) | Useful raw material for how people actually present work | Inspiration, not a method. Copying a gallery entry is how the badge wall spreads |
| [lowlighter/metrics](https://github.com/lowlighter/metrics) | Infographics generator with many plugins (17.6k stars) | Deep statistics for people who want a data page | A different goal: a dashboard, not a profile that explains what someone builds |
| Animated template repos, for example [navi3582/animated-github-profile](https://github.com/navi3582/animated-github-profile) and [rajithdev/profile-forge](https://github.com/rajithdev/profile-forge) | Self-hosted animated SVG headers and cards, some with an Action | Motion without third-party servers, and honest notes about what GitHub strips | Design systems, not judgement about what to say. Easy to produce a striking page about nothing |

What this survey changed here:

1. Platform mechanics were under-specified. They are now a required first step
   and a reference file, because a package that never renders is worthless.
2. The audit only existed for output. The current profile is now scored on the
   same six checks before anything is rewritten, so "after" has a baseline.
3. Widgets were discouraged without offering a path. There is now an explicit
   policy: none by default, at most one if asked, with the third-party cost
   stated and maintenance named.
4. Verification steps were prose. They are now a checklist with the command and
   the expected result for each, including the branch check that catches a
   silently broken hero image.
5. The example needed a score. It now carries a rubric result and a re-check
   date, so the proof claim is specific.

What did not change, because the survey supported it: the two-file package, the
three evidence levels, and the approval boundary. In the files read above, none
of the other skills shipped a plan file with an evidence ledger, a blocking
rubric, and an offline lint together. That is a statement about these files on
2026-12-27, not a claim that no such skill exists.

## Structure decisions

1. Keep name/description in YAML; name remains github-profile-craft.
2. Keep the main file below the standard's 500-line recommendation. Use direct
   references with explicit load conditions, rather than requiring every example
   and evaluation guide on every profile request.
3. Route narrow requests narrowly. A bio edit is not permission for a full profile
   redesign; debugging and general marketing are not profile-skill triggers.
4. Separate live-account evidence from offline snapshots. Never fabricate source
   URLs just to make an evidence ledger look complete.
5. Use deterministic code for repeatable lint, not taste or factual truth. A
   passing script does not mean the biography is accurate or the links resolve.
6. Keep drafts separate from deployment. Installation and platform compatibility
   remain distinct from adherence to the open document format.

## What counts as a useful test

The public authoring guides recommend representative tasks, captured artifacts
and a baseline. We therefore fix the input and scoring rubric before execution.
One thin synthetic profile with inflated marketing and private source material
checks several failure modes cheaply. It does not replace live accounts,
Arabic/bilingual cases, visual-overload cases or different commercial agents.

See ../tests/TEST-RESULTS.md for what actually ran. Fixture definitions are not test passes.

## Source ledger

All below were fetched on 2026-11-21. Sources have no publication date unless
stated on their page; retrieval date is not publication date.

### Primary standards and implementation guidance

- Agent Skills specification, open standard: https://agentskills.io/specification
  Used for required metadata, progressive disclosure and line/size recommendations.
- Agent Skills best practices: https://agentskills.io/skill-creation/best-practices
  Used for concise instructions, explicit reference routing and execution-led revision.
- Anthropic skill-authoring guide: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
  Used for baseline-first evaluation and iterative tests. Product-specific guidance,
  not independent proof that this particular skill improves results.
- OpenAI evaluation guide: https://developers.openai.com/blog/eval-skills
  Used for captured artifacts, small test sets and deterministic checks. We did
  not execute its Codex harness or claim Codex compatibility testing.

### Product/project primary sources

- https://github.com/boffti/github-profile-readme
- https://github.com/VincentXU0304/github-profile-builder
- https://www.skills.sh/jdevalk/skills/github-profile
- https://github.com/birdcar/claude-plugins/tree/main/plugins/github-profile
- https://github.com/rahuldkjain/github-profile-readme-generator

Second survey, 2026-12-27:

- https://github.com/onetechgroupll/github-profile-kit
- https://github.com/priotts/dotprofile-skill
- https://github.com/mrbridgehq/github-profile-optimizer
- https://github.com/pekral/github-readme-generator
- https://github.com/abhisheknaiidu/awesome-github-profile-readme
- https://github.com/kautukkundan/Awesome-Profile-README-templates
- https://github.com/lowlighter/metrics
- https://github.com/navi3582/animated-github-profile
- https://github.com/rajithdev/profile-forge

GitHub mechanics re-read on 2026-12-27:

- https://docs.github.com/en/account-and-profile/how-tos/setting-up-and-managing-your-github-profile/customizing-your-profile/managing-your-profile-readme
- https://docs.github.com/en/account-and-profile/how-tos/setting-up-and-managing-your-github-profile/customizing-your-profile/pinning-items-to-your-profile

These establish advertised scope, not independently verified quality.

### Distribution and measurement sources

- Skills directory documentation: https://skills.sh/docs
  The CLI is from vercel-labs/skills. The directory documents install-based
  telemetry; installs are not retained use, satisfaction or GitHub stars.
- GitHub traffic documentation: https://docs.github.com/en/repositories/viewing-activity-and-data-for-your-repository/viewing-traffic-to-a-repository
  Traffic access requires push access; visitors and clones cover the past 14 days.
  Use short comparable windows and preserve snapshots before data rolls off.

### Limits

No independent controlled profile-skill outcome study was found in the checked
sources. Most available sources are standards, vendor guidance and project
self-descriptions. This supports implementation choices, not superiority claims.
The tempting claim that a profile design causes viral adoption remains unproven.
