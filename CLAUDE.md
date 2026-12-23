# Notes for Claude sessions working in this repository

This repository is documentation only (plus one small script, `tools/addon_map.py`): the shared knowledge base every
WoW addon project of this owner reads first. `README.md` says what is here and how addon projects use it.

## Start at the map, and read by need (S26)

**Every chat, on any of the owner's addons, starts at `ADDON-MAP.md` here**, before opening an addon's repository:
it says which addon owns the job, where two addons depend on each other, and which sections of which document the
job needs. Its section 5 is the reading rule: one repository, the short handoff, the quick start by section, `grep`
in the big files, never a changelog whole. Where an addon's `CLAUDE.md` says to read a whole document first, the
map's narrower list is what the owner wants (2026-12-23). A chat that changes what one addon offers another, or adds
an addon, a saved table or a slash command, fixes the map in the same chat; a chat that raised a version runs
`python3 tools/addon_map.py --write` at its end.

## Rules

- **The game is World of Warcraft: Forever, not WoW Classic.** Do not search for, read, cite or reason from
  Classic documentation, Classic forum posts, Classic addon guides or TradeSkillMaster's Classic data, and never
  write any of it in here as how this game works. Go by what the owner reports from the game, the `forever` branch
  of `Gethe/wow-ui-source`, and Forever addons that work. Name outside material as general and unchecked for Forever.
- **Every claim about the game carries a confidence tag** (`README.md`, "Confidence tags"): [doc], [source],
  [game], [sim] or [unverified]. A [game] fact names the client build it was seen on when that is known.
- **Correct, don't duplicate.** When a finding changes something already written, edit the text in place. Keep one
  statement of each fact.
- **General only.** A fact about the client or its API belongs here. A fact about one addon's commands, settings
  or code stays in that addon's repository; a link to the addon's file as a worked example is fine.
- **Keep files readable in one sitting.** A new large subject gets its own file under `research/`, listed in the
  README's table.
- Plain words, written for the owner. No versions or changelog: this repository ships nothing.
- **Every new rule, standard or guideline gets a numbered entry in `STANDARDS.md` in the same commit** (date, the
  rule in one line, where to read it, which addons had it). A change to a rule is a new entry naming the one it
  replaces. Findings about the client (an API's behaviour, a quirk) are not standards and get no entry: the commit
  subject records them.

## Workflow

Several chats, in several projects, may change this repository at the same time. Each works on its own
`claude/...` branch and lands on `main`:

1. `git fetch origin main` and base the branch on `origin/main` (rebase if behind).
2. Commit, with a subject that says what was learned or changed, e.g. `Mailbox: TakeInboxItem fires BAG_UPDATE_DELAYED
   once per mail [game, 1.60.1]`. Keep committing locally as the chat learns more; do not push after each commit
   (S24: pushes cost free GitHub Actions minutes).
3. At the end of the session, or when the owner asks for a push: `git fetch origin main`; if `origin/main` moved,
   `git rebase origin/main`; push the branch; then fast-forward `main` with `git push origin HEAD:main`. Never
   force-push `main`. If the push to `main` is rejected, start from step 1. Do not end a session with commits that
   have not reached `main`: the container that holds them does not last.

The owner has approved fast-forwarding `main` this way for this repository.
