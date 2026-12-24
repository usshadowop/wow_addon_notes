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

## Rules for every addon repository (the one shared copy, S27)

These used to be repeated in each addon's `CLAUDE.md`. They are kept here once; an addon's `CLAUDE.md` gives its
names (`<Addon>` is the addon's folder and `.toc` name, `<repo>` its GitHub repository) and only what is particular
to it. Where that file says otherwise, that file wins. If this file is not already in the chat, read this section
before working in an addon repository.

**Before anything, every time**

1. Latest code: before you read code, answer a question, run tests or build the zip, `git fetch origin main`; then
   fast-forward (`git merge --ff-only origin/main`) when your branch has no commits of its own, otherwise
   `git rebase origin/main`. Check that `git log -1 --oneline` and `## Version:` in `<Addon>/<Addon>.toc` match the
   newest `main`. Do it again before each of those steps: other chats move `main` while you work. A fresh checkout
   can sit on an old `claude/...` branch; never answer from one. Name the version when you tell the owner what you
   looked at.
2. Read by need (S26, above): the map, the repository's `docs/HANDOFF.md` (where the last chat left off; a chat that
   ends a stretch of work brings it up to date and keeps it short), the rows of `docs/CODE-OVERVIEW.md` for the files
   in hand, `research/AUCTION-HOUSE-SPEED.md` before touching anything that searches or buys at the auction house.
   If this repository is not attached to the chat, say so to the owner rather than work from memory of it.
3. Findings that hold for any addon are committed here in the same chat that learned them (the Rules and Workflow
   below). What is particular to one addon stays in its repository.
4. Standards: `STANDARDS.md` numbers every rule the owner has set, and each addon's `CLAUDE.md` has a marker,
   "Notes read up to: S<n>". If the list has newer entries about what an addon must do, tell the owner what they are
   in one line each and ask which to adopt; change nothing for them until he says so; then move the marker (a
   documentation-only commit). Ways of working (S24, S26, S27, S28) need no such question: they hold everywhere.

**The owner's standing rules**

- **This game is World of Warcraft: Forever, not WoW Classic** (Interface 16001, the `_forever_` folder, the modern
  `C_AuctionHouse` API). Its items are vanilla-era, but it is not Classic, Classic Era, Season of Discovery or any
  other Classic flavour. Do not search for, read, cite or reason from Classic documentation, Classic forum posts,
  Classic addon guides or TradeSkillMaster's Classic data, and never present them as how this game works: the owner
  has had to correct this several times. Go by these notes, the addon's code and docs, the `forever` branch of
  `Gethe/wow-ui-source`, and what the owner reports from the game. When outside material is the only source, name it
  as general and unchecked for Forever.
- **Never use the whisper / "pst" sound (`SOUNDKIT.TELL_MESSAGE`).** It makes the owner think a whisper came in. Use
  another sound (a coin, the alarm clock, the raid warning). The tests fail if an addon file names it.
- **A Pause switch (S13)**, the first option in the settings and the slash command's `pause` word: the whole addon
  off (no events, ticks, keys, hooks or windows; the records go on, S31) without the AddOns list and without a /reload; the settings stay
  within reach. `research/OFF-SWITCH.md`; the addon's pause tests fail when a handler is not guarded.
- **Ask before altering a feature that already exists (S22).** A change that only adds (an option, window or
  command) needs no word from the owner. A change that would break or alter what the addon already does (how a
  feature works, how it is opened, what a setting means, what a key or the wheel does, a default) is shown to him
  first, a line or two per feature, and is not pushed until he says so. The changelog entry names what was altered.
- **One project for the auction house addons (S28, replaces S19 for them).** Every addon in `ADDON-MAP.md` is worked
  on in the owner's AH Add-Ons project; no asking first, no handoff pastes. Ask before working on an addon that is
  not in the map: it has its own project and the message may be in the wrong one.
- **GitHub is the source of truth (S8).** Never edit the live AddOns or Drive folder and back-port.
- **Save tokens (S6):** mechanical sub-work (bulk fetching, data extraction, sweeps over many files, simple edits)
  goes to Haiku or Sonnet subagents with a clear, narrow brief; the main model keeps planning, design and hard
  debugging. A long browser lookup runs as one script inside the page, checked on rarely.

**Keep `main` in sync; commit locally, push rarely (S24)**

Several chats work on a repository at once, each on its own `claude/...` branch. `main` is the line every chat
starts from, so it must end up holding every finished commit. The owner has approved fast-forwarding `main`; it is
expected, not a push to the wrong branch.

- Commit every change on your branch as it is made (version, changelog, tests run first). Do not push after each
  commit: a push spends the owner's free GitHub Actions minutes. Push at the end of the session, or when the owner
  asks (any message of his with "push" in it). Until then tell him what is committed and waiting.
- The Drive folder does not wait for the push: after every commit that changes the addon, copy `<Addon>/` from the
  local checkout into `G:\My Drive\Wow Add Ons\<Addon>` at once (replace the old one; `device_commit_files`), so he
  can /reload and test. The game's AddOns folder points there. Release zips stay out of that folder (project files).
- To push: `git fetch origin main`; if `origin/main` is not an ancestor of `HEAD`, `git rebase origin/main` and run
  the tests again; push your branch (`--force-with-lease` is fine on your own branch); then `git push origin
  HEAD:main` and give the owner `https://github.com/usshadowop/<repo>/archive/refs/heads/main.zip`. Never
  force-push `main`, never merge over someone else's commits. A rejected push to `main` means another chat moved
  it: start again from the fetch.
- Never end a session with commits that have not reached `main`: the container that holds them does not last.

**Versions and changelog**

The owner rolls back by version number, so every change to an addon gets one. A commit that changes anything under
`<Addon>/`:

1. Raises `## Version:` in `<Addon>/<Addon>.toc` (`MAJOR.MINOR.PATCH`): PATCH for a fix that adds nothing, MINOR for
   a new feature, option or changed behaviour, MAJOR only when saved settings stop working with older builds.
2. Adds an entry for that version to `CHANGELOG.md`, above the previous one, in plain words for the owner: what
   changed, what to watch for, what was not tested in game, whether saved settings changed.
3. Starts its commit subject with the version: `v1.2.0: ...`.

Each entry has a `Build:` line with the zip link for its commit; that is what the owner downloads to go back. Tags
are not used (these sessions may not push them). A commit cannot name its own hash, so the newest entry reads
`Build: newest on main` with the `archive/refs/heads/main.zip` link, and whoever adds the next entry first fixes the
one below: the hash from `git log -1 --format=%H origin/main -- <Addon>/<Addon>.toc` and
`https://github.com/usshadowop/<repo>/archive/<hash>.zip`.

If a rebase conflicts in the `.toc` or `CHANGELOG.md`, another chat took the number: keep its entry, give yours the
next one. A change that adds or removes a file or a saved table, or changes a main flow, updates
`docs/CODE-OVERVIEW.md` in the same commit. Commits that touch only tests or documentation keep the version.

The zip for the owner: `git archive --format=zip -o <Addon>.zip HEAD <Addon> CHANGELOG.md`.

**Tests**

`python3 tests/run.py` runs the addon's headless suite under Lua 5.1 (`lua5.1` on PATH or `pip install lupa`) on a
fake client (`tests/wow_stub.lua`; quick start section 15). Run it before every commit that changes the addon and
before every push. When the game disagrees with the stub, the game wins: fix the stub, and mark facts that only the
stub has shown [sim] here.

## Rules for this repository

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
