# Worked dry run: proof before polish

Date: 2026-11-21. This is a draft demonstration, not a deployed profile or a
claim that the skill was benchmarked across different agents.

The example uses only Mohamed's already-public repository information and a
limited inspection of two source/config files. It does not expose private
account data. It is deliberately narrower than a full profile audit: current
pins, every public repo, and live demos were not fully inspected.

## Positioning decision

Compare: generic full-stack developer, visual map builder, or builder of tools
that make hidden software behavior visible. Choose the last as a provisional
angle: it connects a wrong-account testing lab with a route/GPS interface
without inventing a job title or customers.

Chosen hook: **The tool call passed. The wrong account changed.**

Rejected hook: **Building the next generation of intelligent applications.**
It could describe almost anyone and offers no reason to open a project.

## Example PROFILE-README.md

The block below is complete proposed copy. It has not been applied.

```markdown
# Mohamed Khairy | محمد خيري

### The tool call passed. The wrong account changed.

I build tools that make software behavior easier to inspect, from AI agents
choosing between accounts to browser-based route and GPS interfaces.

## Start with Agent Account Lab

An agent can have permission to both accounts and still change the wrong one.
[Agent Account Lab](https://github.com/mohamed-khairy-5i/agent-account-lab)
explores that failure with synthetic accounts, mock file operations, and
trace-based evaluation.

The question is not only "did the call succeed?" It is "did the intended
account and file change?"

**For:** people building or evaluating tool-using agents.
**Open:** the repository for scenarios, evaluation rules, and setup.

## Also building: OpenTrack OS

[OpenTrack OS](https://github.com/mohamed-khairy-5i/opentrack-os) explores
browser-based mapping, routing, and GPS interfaces with Arabic and English UI.
Its local driver code uses browser geolocation and a BroadcastChannel for
same-origin browser messaging. It is a prototype, not a claim of a complete
cross-device fleet backend.

**For:** developers exploring a map or driver interface.
**Open:** the repository to inspect the implementation and setup.

## Inspect the work

Start with the synthetic account scenarios, or inspect the browser driver
implementation. Both repositories explain their setup and scope.

[Explore the testing lab](https://github.com/mohamed-khairy-5i/agent-account-lab)
```

## Example PROFILE-PLAN.md

### Bio proposal

> Building tools that make software behavior visible: AI-agent account testing,
> browser maps, and Arabic/English interfaces.

This is a draft. Check the current live bio field limit before applying.

### Pin and metadata proposals

1. **agent-account-lab** first, because it illustrates one clear failure in a
   memorable sentence. About: "Synthetic multi-account tests for tool-using
   agents: detect successful operations against the wrong account."
   Topics: `agent-testing`, `multi-account`, `tool-calling`, `synthetic-data`.
2. **opentrack-os** second, as a more visual supporting artifact. About:
   "Browser map and driver-interface prototype with routing, geolocation,
   and Arabic/English UI."
   Topics: `geolocation`, `leaflet`, `typescript`, `rtl`, `prototype`.

This is a two-project example, not a final recommendation over all public repos.
Do not unpin other work without auditing it and getting approval.

### Evidence ledger

| Claim | Evidence and level | Boundary |
|---|---|---|
| Account-selection testing is the lab's focus | Public repository README, owner-stated | Not an independent performance evaluation |
| The lab defines test and validation scripts | `package.json`, observed by file read | Commands were not run |
| Driver code uses geolocation and BroadcastChannel | `src/app/driver/page.tsx`, observed by file read | No cross-device backend or end-to-end behavior verified |
| Map project offers Arabic/English UI | `src/app/driver/page.tsx`, observed by file read (language toggle and RTL direction) | Full language coverage not tested |

Sources checked on 2026-11-21; the driver page was re-read on 2026-12-27:

- https://github.com/mohamed-khairy-5i/agent-account-lab
- `package.json` retrieved from that repository through GitHub's file API.
- https://github.com/mohamed-khairy-5i/opentrack-os
- `src/app/driver/page.tsx` retrieved from that repository through GitHub's file API.

### Before/after improvements

- Replace broad identity copy with a precise wrong-account failure hook.
- Replace stack-first project labels with problem, behavior, and next action.
- Drop unverified numerical scores and zero-cost/production guarantees.

### Highest-value next evidence

- Capture one short, reproducible lab trace showing a wrong-account mutation
  and the evaluator flagging it. Label mock/synthetic data on the capture.
- Verify a documented map setup, then capture the actual working interface.
- Resolve the map's local-browser messaging boundary before suggesting a real
  fleet use case. A polished screen does not establish a fleet backend.

### Honest experiment

If the owner approves a profile update and has traffic access, compare traffic
and referring sources over comparable periods before/after, noting release or
posting changes. Do not attribute every star to the README. No traffic data was
read for this example.

### Checks

- Public source descriptions read: yes.
- Two code/config files read: yes.
- Profile changes: none.
- External metrics or real-model benchmarks reproduced: no.
- End-to-end map/demo tested: no.
- Full profile and pin audit: no, this is a limited example.
- Render and structural checks: see the creation test record in EVALS.md.

## Proof record: re-check and rubric score, 2026-12-27

The package above was re-checked against the live repositories, then scored on
the rubric in `SKILL.md`. This is the "one real run" record: a run on a real
public profile, by the same author, not a benchmark.

### What was re-checked

- `mohamed-khairy-5i/agent-account-lab` is still public, TypeScript, last
  updated 2026-11-09, description: "Synthetic multi-account testing for AI
  agents: detect wrong-account tool calls even when both accounts are
  authorized." Read through the GitHub API.
- `mohamed-khairy-5i/opentrack-os` is still public, TypeScript, last updated
  2026-11-09. Its description reads "The Zero-Cost, Drop-in Open Source
  Alternative to Google Maps & Google Fleet Engine". That is owner-stated
  marketing with an unverified cost claim, so the proposed copy does not repeat
  it, and this example still calls the project a prototype.
- `src/app/driver/page.tsx` on the default branch still uses browser
  geolocation and `BroadcastChannel`, which is what the ledger claims. The file
  was fetched and read; no command from either repository was run.
- Links in the proposed README resolve to the two repositories above.

Not re-checked: pins, the live bio field, the profile README as rendered, and
whether either project runs. The bio limit is still marked "check before
applying" because it was not verified this round.

### Rubric score for this package

| Dimension | Score | Reason |
|---|---:|---|
| Positioning | 2 | One concrete angle, the wrong-account failure, with no invented title |
| Evidence | 2 | Four claims, each with a source, a level, and a stated boundary |
| Project value | 2 | Problem, behavior, and next action for both projects, and the weaker one is labelled a prototype |
| First screen | 2 | Hook, one-line intro, and the primary project all appear before any scrolling in plain Markdown |
| Visual restraint | 1 | Text-only with no visual accent, and no rendered light/dark or 390px check at this revision |
| Reuse readiness | 2 | Complete README plus bio, pin order, About text, and topics |
| Honesty | 2 | The unverified cost and fleet-backend claims are omitted or qualified |
| Approval safety | 2 | Draft only, with an explicit stop before any profile change |

Total: 15/16. The single 1 is the missing rendered check, which the rubric says
cannot earn full visual credit. The package is ready to review, not proven good.

### Limits of this record

- Same author wrote the skill and judged the output. Not blind, not independent.
- One run, one profile, one agent. The six fixtures in `EVALS.md` were not run
  by a second agent.
- No profile change was applied, so there is no before/after traffic, no star
  change, and no evidence that the copy performs better in the wild.
- The next useful step is a second agent running fixtures A to F, then a real
  owner-approved update with traffic snapshots on both sides.

## Why this is more than a nicer adjective

The first line points to a specific failure. The featured project explains who
would use it. The second project is described without claims its inspected
transport cannot establish. The result still needs real demonstration assets,
but it gives an agent a concrete standard to meet rather than "make it pop."
