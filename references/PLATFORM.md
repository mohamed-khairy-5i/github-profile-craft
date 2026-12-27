# Platform mechanics, widgets and verification

Load this when you are about to touch a live profile, when the README is not
appearing, or when the owner asks for a stats card or automation. Everything
below was read from GitHub's own documentation on 2026-12-27 unless marked
unverified. Re-check it if you are reading this much later.

## When the profile README appears

GitHub displays a profile README only when all of these hold:

- A repository exists whose name matches the GitHub username.
- That repository is public.
- It contains a file named `README.md` in its root.
- That `README.md` contains some content.

Two exceptions worth knowing before you promise anything:

- Profile READMEs are not available to managed user accounts.
- A public repository with the same name created before July 2020 will not show
  its README automatically. The owner has to open the repository and use
  "Share to profile" once.

The README disappears again if it is emptied or removed, if the repository is
made private, or if the repository name stops matching the username.

Source: https://docs.github.com/en/account-and-profile/how-tos/setting-up-and-managing-your-github-profile/customizing-your-profile/managing-your-profile-readme

## Branch names and raw images

A raw URL such as `https://raw.githubusercontent.com/<user>/<user>/main/hero.svg`
contains the branch name. Write `master` when the repository uses `main` and the
image returns 404 with no visible error on the profile. Record the default branch
in the plan, and check the branch again immediately before handing the files over.

## Pins

The profile shows up to six pinned repositories and gists, combined. Pins are
ordered by hand, and the order is a decision the owner makes. Propose an order
with one reason per slot, and do not imply the owner can pin more than the limit.

Source: https://docs.github.com/en/account-and-profile/how-tos/setting-up-and-managing-your-github-profile/customizing-your-profile/pinning-items-to-your-profile

## Bio and other fields

The bio has a length limit that GitHub can change. Do not quote a number from
memory. Open the owner's profile settings or the current profile reference page,
confirm the limit, and check the proposed bio against it before handing it over.
If you cannot check it, say the limit was not verified.

## Widgets, badges and third-party images

Every badge, stats card, streak card, or counter is an image loaded from another
server when someone opens the profile. That means:

- The third party sees a request each time the profile is viewed, and may see
  referrer and approximate location data. Treat this as a privacy tradeoff and
  tell the owner, rather than describing the widget as decoration.
- The page breaks or shows a placeholder when that service is slow, rate-limits,
  or shuts down.
- Some services require a token or a workflow to keep data current. That is
  maintenance the owner is taking on.

What this skill allows: no widgets by default. If the owner asks for one, at
most one stats card with the same theme as the rest of the page, real alt text,
and a note in the plan about who maintains it and what breaks if it stops.

What it does not allow: visitor counters, tracking pixels, analytics snippets,
or anything that reports on the visitor rather than the owner.

## Automation

A scheduled workflow that has stopped produces stale content that looks live.
Before recommending automation:

- Check the current GitHub Actions documentation for how scheduled workflows
  behave after a period without repository activity, and state what you found
  rather than quoting a remembered number.
- Write the workflow so a failure is visible, and tell the owner what to check
  when the numbers stop changing.
- Keep the human-readable copy in the README itself, not only in generated
  output. If the job dies, the page should still say what the person builds.

## Verification checklist for a live profile

Run these against the real account before reporting the package as applied, and
record the result of each as checked, failed, or not checked.

1. `gh repo view <user>/<user> --json name,visibility,defaultBranchRef` confirms
   the repository name, that it is public, and the default branch. Without `gh`,
   open the repository page and read the same three facts.
2. `gh api users/<user> --jq '{bio, blog, company, location, twitter_username}'`
   or the profile page itself confirms the current bio and links, so your
   proposal does not duplicate or contradict a field the owner already set.
3. Open every image URL you put in the README on the branch you wrote into, and
   confirm the image loads rather than a 404 page.
4. Open the profile page and confirm the README renders above the repositories,
   in the light theme and the dark theme.
5. Narrow the window to roughly 390px, or check the same content in a phone
   viewport, and confirm nothing is cut off or unreadable.
6. Confirm every link resolves to the page you claim it points to, including
   contact links.

## Out of scope here

Organization profile pages, GitHub Enterprise instances, and managed user
accounts have different rules. Their documentation was not read for this
reference, so do not extend these instructions to them. Say the mechanics are
unverified for that case instead of guessing.
