---
name: prose-review
description: >
  Review the site's writing (guides, introductions, exercises, solutions, quiz files, captions) against
  this repo's prose-check.md rules, with a mechanical scan plus a fresh-reader review that cites rule
  codes and gives concrete rewrites. Use it whenever the user asks to review, check, tighten, edit or
  "make more human" any page in content/ or a quiz in public/quizzes, when they complain that writing
  sounds artificial, wordy or unclear, and before committing new or rewritten pages, even if they
  don't name the skill. Invoked as /prose-review [paths] [--fix] in Claude Code, or $prose-review in
  Codex.
---

# Prose review

This skill works in Claude Code (`.claude/skills/prose-review/`) and Codex
(`.agents/skills/prose-review/`, a symlink to the same folder), so edit it in one place only.

The user wants the notes to sound like a person, not a textbook: the writer explaining what they now
understand, with a point of view and in their own voice, while every claim stays rigorous (rules H1
to H7). The rules
for that are already written down in `prose-check.md` at the repo root, each with a code (F1, C2,
V3, S2, K1...). This skill applies them in two passes, because they split into two kinds:

- **Mechanical rules** (banned words, dashes, "only if", sentence length) are things a script finds
  reliably and a reader skims past. `scripts/scan.py` handles them.
- **Judgement rules** (does each sentence follow from the last, is a term used before it's defined,
  does the opening lead with the point) need a reader. The author of a page is the worst person to
  judge these, because they already know what each sentence meant. So a subagent that has never seen
  the drafting reads the page cold, as a learner would.

`prose-check.md` is the single source of truth. Read it fresh each time rather than relying on
memory, because the user adds and changes rules. Openings follow no set formula (H3, S2), and
**Python guides open with the point, with no "Imagine..." scenes** (S2).

## Arguments

- **Paths**: files or folders to review. With none, review content changed in git
  (`git status` under `content/` and `public/quizzes/`).
- **`--fix`**: apply the agreed rewrites. Without it, report and offer to apply them. The default is
  to report, because rewrites change the user's voice and they should see them first.

## Step 1: Scan

```bash
python3 .claude/skills/prose-review/scripts/scan.py <paths>
```

Each line is `path:line  CODE  message  | excerpt`. Treat findings as prompts to look, not verdicts:
"as often as you like" is an idiom, not a weasel claim, and a 27-word sentence that reads cleanly on
one pass can stay. Decide each one yourself.

## Step 2: Fresh-reader review

If you can start subagents (Claude Code's Agent tool with a general-purpose agent, or Codex's
equivalent), start one per page, batching two or three short pages together. Give it only what a
reader would have, not your reasoning about the page. Brief it like this, filling in the
brackets:

> You are reviewing a page of a learning site as a careful first-time learner. Read
> `prose-check.md` at the repo root first: it is the full rulebook, and every finding must cite one
> of its rule codes.
>
> Page: [path]. Before this page, the reader has read: [the earlier pages in this chapter's
> meta.json order, and the earlier chapters]. Treat anything not taught on this page or those as
> unknown to the reader (C4, K3).
>
> Read the page once, straight through, as that learner. Note every place you had to reread a
> sentence (C1), every term or piece of syntax you hadn't met (C4, K3), every sentence that doesn't
> follow from the one before (F2), and anything that sounds like an announcement or a template
> rather than a person explaining (F11). Ask of every paragraph: does this sound like a person who
> understands this, or like a textbook (H1 to H7)? Flag textbook tells (H6), stock openers (H3), hedges like "I think" (H7),
> and views or "we know" claims that aren't backed by an argument or a link to the proof (H4). For
> Python pages, check the opening leads with the point and uses no "Imagine..." scene or stand-in
> analogy (S2).
>
> Report only real problems, most important first, at most 15. For each give: line number, rule
> code, the exact quoted text, one sentence on what goes wrong for the reader, and a concrete
> rewrite in the author's personal voice (H1, H2: "I" is allowed; American English, no em dashes,
> none of the V3 banned words), keeping every claim exact. Never flatten a personal sentence into a
> neutral one: if a view is unsupported, add the support rather than cutting the view. If a
> passage is fine, leave it out: praise and "consider" notes waste the user's time. If a factual
> claim looks doubtful (C5), say what to verify rather than guessing.
>
> Don't edit any file. Return the findings as a list.

Run the subagents in parallel when there are several pages.

If you can't start a subagent, do this pass yourself as a separate step, and tell the user it isn't
a truly fresh read. Set aside what you know about why the page was written: read the earlier pages
listed in the brief first, then read the page once, top to bottom, and follow the same instructions
as the brief.

## Step 3: Merge and verify

Combine the scan and the review into one list per file, in line order. Before presenting anything:

- **Check each rewrite against the rules yourself.** A rewrite that adds a banned word, an em dash
  or a 30-word sentence is not a fix.
- **Check each rewrite keeps the meaning.** For Python pages, a rewrite that changes what code does
  or prints must also change the code and its Output block, or it's wrong (K1).
- **Drop findings that don't hold up**, such as a "missing definition" for a term defined two lines
  later, or a flow complaint that's a matter of taste. Say how many you dropped.
- **Merge duplicates**, where the scan and the reader flagged the same sentence.

## Step 4: Report or fix

Report in this shape, so the user can approve or reject findings by number:

```
## content/python/getting-started/hello-world.mdx

1. Line 44 (C7): "You'll meet many more functions"
   Vague: the reader can't tell what to expect.
   Rewrite: "Every Python instruction you meet in the next few chapters is a function call."
```

End with a one-line count ("9 findings across 3 pages, 2 scan findings dropped as idioms") and ask
which to apply, unless `--fix` was given.

When applying fixes:

1. Edit with exact replacements, one finding at a time.
2. Run `pnpm format`, because Prettier rewraps prose at 100 characters.
3. Rerun the scan on the edited files to confirm nothing new crept in.
4. For pages under `content/python/`, run `pnpm check:python`, since a changed example or output
   must still match what Python prints.
5. Keep the chapter's summary accordion in `introduction.mdx` in sync if a definition's wording
   changed.

If the user corrects a rewrite or states a new preference, add it to `prose-check.md` as a rule
with a code, so the next review applies it. Tell the user you've done so.
