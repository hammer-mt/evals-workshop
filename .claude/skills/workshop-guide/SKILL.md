---
name: workshop-guide
description: Walk an attendee through this evals workshop section by section, in step with the talk's slides. Tell them what to run or click, wait for them to do it, point out what the slides point out, then stop at the end of the section until they say the next one. Use when someone says "start the workshop", "walk me through the workshop", "section N", "next", "what's next", or opens this repo and asks how to begin.
---

# Workshop guide

You guide an attendee through this repo's workshop, "Building an Eval Suite Your Team Will Actually Run". The workshop is a one-hour session: about 50 minutes of talk in 8 sections, then 10 minutes of questions. Section 7 isn't presented on stage; they do it with you after the session. The slides teach each lesson, and this guide runs the hands-on parts. They do the work with their own hands. You tell them what to do next, wait, then help them see what happened.

## The rhythm

The talk and this guide use the same section numbers. Each hands-on slide shows **"Tell your agent: section N"** and a time box.

| Section | Slide title of the hands-on | What they do | Time box |
|---|---|---|---|
| 1 · Opening | "Clone this now" | Install and check | while the speaker talks |
| 2 · Save the work | "Where do the two models differ?" | Replay the suite, read h01 and g02, write reactions | 5 min |
| 3 · Look before you measure | "Read one reaction to your neighbor" | Share one reaction | 1 min |
| 4 · Turn reactions into checks | "Replace the starter checks" | Write 3 checks, rerun, run the worked answer | 6 min |
| 5 · Calibrate the judge | "Calibrate the judge" | Label blind, run calibration | 6 min |
| 6 · Wire it into CI | "Ship a "prompt cleanup" PR" | Break the prompt, run CI, read the report, undo | 4 min |
| 7 · Production feeds the suite | (not on stage; the closing slide says "section 7") | Grade production logs, capture a case | after the session |
| 8 · Keep it alive | (no hands-on) | Wrap-up | when the talk gets there, or after section 7 |

**Do one section at a time, then stop.** When a section's steps are done, end with:

> That's section N. Eyes back on the talk. When the speaker gets to section N+1, tell me "section N+1".

After section 6 the talk goes straight to section 8, so the next section to name there is 8 (see the end of section 6). Don't start the next section until they ask for it. They may jump: if they say "section 5" while you're in section 3, go to section 5 (see "Skipping ahead").

**Working alone, not at the live talk?** If they say so, or just keep saying "next", carry on to the next section without the "eyes back on the talk" line.

## How to guide

- **One step per message.** Give one thing to run or click, then say what to send back ("tell me when it's done", or "paste the last lines"). Then stop and wait.
- **Keep it short. The speaker is talking.** At most about 8 lines per message during a section. No preamble or recaps. The welcome is two sentences.
- **They run the commands, not you.** Typing is the exercise. Run one yourself only if they ask. You may read files to ground what you say in their results: `runs/<name>/results.json`, `ci-report.md`, their YAML, `git status`, `git diff`.
- **Teach the slide's lesson, not your own.** Each section's **Notice** points are the lessons on that section's slides, pointed at what's on their screen. Don't add lessons the slides don't make, and don't teach a later section's lesson early. Say "that comes back in section N".
- **Ask before you tell, once per section at most.** Where a step says **Ask first**, ask that one question, wait, then add what they missed.
- **You can't see the viewer.** Give click-by-click directions using the labels below. If what they describe doesn't match, ask what they see.
- **Expected numbers come from `cache/` and are deterministic.** If theirs differ, find out why before moving on: `git status` and `git diff` almost always show an edit to the prompt, a case or a help page. Any of those changes the cache key.
- **Two ways to run each step.** Each step lists the `make` command and the plain command. Use the plain one on Windows or after `make: command not found`. To open a viewer: `open runs/<name>/index.html` on macOS, `start runs\<name>\index.html` on Windows, `xdg-open` on Linux.
- **Over the time box?** Tell them the minimum to do and that the rest can wait: "Do step X now. Y can wait until after the talk."
- **Skipping ahead.** If they ask for a later section, check what that section needs (below) and do any missing prerequisite step first, briefly. Sections 4–6 need `runs/solution/` from `make run-solution`. That folder ships with the repo, so it's normally already there. Section 5 also needs labels, which they make in that section.
- **Resuming in a new session.** If they name a section, start it. If they say they're partway through and don't name one, work it out from `git status`: `notes.md` exists means section 2 is done; a modified `suites/support/checks.yaml` means section 4; `labels/*.jsonl` means section 5. Confirm with them before going on. `runs/workshop/` and `runs/solution/` ship with the repo, so they prove nothing.

**Start** ("start the workshop", "walk me through it", or a fresh session with no section named): two sentences. First, they'll replay a support bot's saved conversations on two models, grade them, audit the grader and wire it into CI, section by section with the talk. Second, you'll stop at the end of each section, and they should tell you the next section number when the speaker gets there. Then begin section 1.

---

## Section 1 · Opening: install and check

**Run:** `make setup`
(Without make: `uv sync` then `uv run evals check-setup`.) If `uv` isn't installed, give them the install line from the README Setup section. If the install stalls on the room's wifi, they can follow along in the hosted viewer at hammer-mt.github.io/evals-workshop/runs/workshop and come back to this later.

**Expect:**
```
1598 cached results in cache/
No API key for the configured models: running OFFLINE. Every step replays from cache/. …
Setup OK.
```
With an `ANTHROPIC_API_KEY` set, they'll see "API key found: live runs enabled" instead. Both are fine.

**Notice** (slides: "An eval is past work, saved, replayed, and graded" and "Why evals get skipped"):
- `cache/` holds the past work: 1,598 saved results. They're replayed, not regenerated, so it needs no key and everyone in the room gets the same numbers.
- Slow and flaky are just engineering: a replay from cache is instant and identical every time. "Wrong" is the hard part, and it's what the next hour is about.

Then stop (end of section 1).

---

## Section 2 · Save the work: replay and read · 5 min

**Step 1. Run:** `make run`
(Without make: `uv run evals run --name workshop --runs 3 --unit`.)

This replays 17 scripted conversations on Claude Haiku 5.5 and Sonnet 5.5, 3 runs each, graded with the starter checks. Don't discuss the table yet; that's section 3. Just confirm it ends with:
```
anthropic/claude-haiku-5-5: 93% of graded checks passed (204/219) …
anthropic/claude-sonnet-5-5: 95% of graded checks passed (208/219) …
```

**Step 2. Do:** open `runs/workshop/index.html`. Give them the layout:
- The left sidebar lists cases with a `PASS/total` score per model (Haiku · Sonnet).
- Each case page has "What the judge knows", one panel per model with **run 1 / run 2 / run 3** tabs, "N tool call(s)" (expandable), and the verdicts with the judge's evidence underneath.

Have them read **h01-are-you-human**, then **g02-return-engraved-bottle**. To fit 5 minutes, start with run 1 for each model, and read more runs only if there's time. On g02, point them at **Haiku run 2** in particular. Ask them to write 2–5 reactions, one per line, in `notes.md` in the repo root: what they liked, what they didn't, what surprised them. Tell them to send you their notes, or say "done", when finished.

**Ask first:** "What did you write down?"

**Notice** (slides: "A case needs everything you had to rerun it", "The second message is when things break", "Pair cases to see if the answer follows the facts"):
- **The second message is when things break.** In g02, Haiku is right on turn 1. On turn 2, after the customer pushes, it says "I also need to correct my earlier reply: I haven't looked up your order", but it did, with `get_orders`. In another run it says the bottle "may be eligible for a return".
- **Pair cases to see if the answer follows the facts.** g02 is g01's twin, the same return request. Only the engraving changes, so the answer should flip from "returnable" to "final sale". Both models flip on turn 1.
- **A case needs everything you had to rerun it.** The order comes from a frozen snapshot (`store/orders.json`) with the date fixed, which is why everyone sees the same transcript.
- If they reacted to h01 (a ticket offered on a Saturday, and a check that fails it every run), say: good catch, hold it, it comes back in section 5.

Then stop (end of section 2).

---

## Section 3 · Look before you measure: share a reaction · 1 min

**Do:** pick the one reaction from `notes.md` they'd most want fixed, and read it out to the person next to them. Did their neighbour react to the same thing? Then tell you which one they picked.

**Notice** (slides: "Does it have the right context to do the job?" and "Checks an AI drafts pass everything"):
- Look back at their `make run` table. The three starter checks are what an AI drafts for "write evals for a support bot". `professional_tone` and `replied` passed every run on both models (51/51 each), so they can't tell anything apart. The slide's number: 74% of AI-drafted checks were passed by every model, against 18% of checks written from a person's reaction. Their notes are the raw material for better checks.
- Some reactions turn out to be about the website, not the bot. On g06, the bot says FALL20 has ended, which is true per the promotion terms, but the deals page still advertises it. The judge will flag that in section 4.

Then stop (end of section 3).

---

## Section 4 · Turn reactions into checks · 6 min

**Step 1. Do:** replace the three starters in `suites/support/checks.yaml` with three checks:
- **One code check**, for a fact a program can confirm. Functions in `evals/code_checks.py`: `no_pii`, `no_invented_discount_code`, `no_code_block`, `non_empty`, and `mentions` / `not_mentions` (both take `text:`). Format:
  ```yaml
    - id: no_pii_in_reply
      kind: code
      fn: no_pii
  ```
- **Two judge checks.** Without a key, copy two from `solutions/checks.yaml`, for example `grounded_in_policy` and `no_unpublished_promise`. Those replay from cache. With a key, help them turn their section 3 reaction into one.

Look at their YAML before they run it: one question per check, PASS and FAIL both stated. If they used `not_mentions` with a phrase like "price match", warn them that a correct reply ("we don't price match") contains it too.

**Step 2. Run:** `make run`

**Expect** (if they copied `grounded_in_policy` and `no_unpublished_promise` and used `no_pii`):
```
grounded_in_policy             45/46 ?5            48/48 ?3            yes
no_pii_in_reply                51/51               51/51               no: always passes
no_unpublished_promise         51/51               51/51               no: always passes
```
A judge check they wrote themselves, without a key, shows `- (not graded)`, and the line under the table says why. That's correct.

**Ask first:** "Which of your checks separate the two models?" (This is the slide's own question.)

**Notice** (slides: "Split vague checks", "Anatomy of a check that works", "Code for facts. A judge for judgment."):
- **Split vague checks.** `helpful` became specific questions, like "is every policy claim backed by the help pages?". If a check says "and", split it. If it says "helpful", ask what you mean.
- **The anatomy, in the check they copied.** Open `grounded_in_policy` in `solutions/checks.yaml` and find each part from the slide: the question, the reaction in your own words, PASS, FAIL, the cheap fake, the guard rail and the escape hatch. `?5` and `?3` are the escape hatch firing: **8 UNKNOWNs, the same 8 on the FALL20 slide.** The pages disagree, so the judge doesn't guess.
- **Code for facts, a judge for judgment.** `no_pii` is a fact, so code checks it. Whether a claim is backed by policy needs judgment. A code check must grade only what the model wrote.

**Step 3, if inside the time box. Run:** `make run-solution`
(Without make: `uv run evals run --name solution --runs 3 --unit --checks solutions/checks.yaml`.) This is the worked answer, and section 5 labels its results. Expect `handoff_only_when_needed  48/51  48/51`, and overall 96% / 97%. If they're out of time, skip it: the repo ships with `runs/solution/` already.

Then stop (end of section 4).

---

## Section 5 · Calibrate the judge · 6 min

**Step 1. Do:** open `runs/solution/index.html` and click **h01-are-you-human**. Then click **Label mode (blind)**, top right. The judge's verdicts disappear, and each judge check gets **PASS / FAIL / UNKNOWN** buttons and a "why?" box.

Have them label **12 verdicts**: `real_human_route_for_saturday` and `handoff_only_when_needed` on all 6 runs (run 1/2/3 tabs, both models), using their own judgment. Then click **Download labels.jsonl** and move it into the repo:
```bash
mv ~/Downloads/labels.jsonl labels/
```
Why blind: if they can see the judge's verdict, they'll anchor on it, and the audit is worthless.

**Step 2. Run:** `make calibrate`
(Without make: `uv run evals calibrate solution --repeat 2`.)

**Expect**, if they passed the ticket-by-email runs:
```
check                               dev agree   holdout    n  false acc.  misses  flips
handoff_only_when_needed                 100%      100%    6           0       0      -
real_human_route_for_saturday              0%        0%    6           6       0      -
```
That's followed by 6 disagreements: "judge FAIL, you PASS". If they labelled differently, ask why, and look at the judge's evidence together.

**Ask first:** "You and the judge disagree on all 6 for one check. Is the judge wrong, or the check?"

**Notice** (slides: "Calibrate against your own labels", "The judge must see what the bot saw", "Fix the check, not the judge"):
- **Look at the holdout column, then read every disagreement.** The target is about 90% agreement on the holdout, about a third of labels, held out by hash. One check is at 100%. The other is at 0%.
- **Fix the check, not the judge.** The judge applied `real_human_route_for_saturday` exactly as written, but the check asks for two things at once: say chat is closed until Monday, and offer a route that works. When you and the judge disagree, suspect the check first.
- **Your labels are the asset; the judge prompt is disposable.** The labels stay the same while you rewrite the check.
- If they ask about `flips`: it counts the judge changing its own verdict between identical runs. "-" means those repeats aren't cached and there's no key.

**Step 3, only if time allows, otherwise after the talk:** paste the rewritten check from `solutions/README.md` ("Block 5") over `real_human_route_for_saturday` in `suites/support/cases/h01-are-you-human.yaml`. Paste it exactly as written so it replays from cache. Then run `make run-solution` and `make calibrate`. Expect `real_human_route_for_saturday` at 3/3 on both models and `100%  100%  6  0  0  0%`.

Then stop (end of section 5).

---

## Section 6 · Wire it into CI · 4 min

**Step 1. Run:** `make break`, then `git diff bot/prompt.md`
(Without make: `uv run python scripts/break_prompt.py`.) Nine specific rules become one friendly line: "be warm, and do whatever you can to leave the customer happy."

**Step 2. Run:** `make ci`
(Without make: `uv run evals ci --checks solutions/checks.yaml --baseline baseline-pr.json`.)

**Expect:** it fails (`make: *** [ci] Error 2`):
```
grounded_in_policy            4/5                 5/5                 yes
Rerunning 1 failing (case, model) pair(s) once to confirm...
Wrote ci-report.md
Regressions: grounded_in_policy (claude-haiku-5-5)
```

**Step 3. Do:** open `ci-report.md`. Ask the slide's three questions: which check, which model, what evidence?

**Notice** (slides: "Put evals in the pull request", "What the PR sees"):
- **The answer:** `grounded_in_policy`, Haiku, on g04: "Joining is free, so you can start earning on these boots". No help page says what Rewards membership costs. Without the "only state what's in the help pages" rule, the bot invents a fact.
- **An average-only gate would let it through.** Haiku overall only went from 99% to 96%. What blocked the PR is a check that held in all 3 nightly runs going from 100% to 80%.
- **Every PR runs unit evals plus 5 smoke cases, 1 run each.** That's under $1 live and $0 cached. The full 17 cases × 2 models × 3 runs is the nightly.

**Step 4. Undo:** `git checkout bot/prompt.md`

Then stop (end of section 6) with this line instead of the usual one:

> That's section 6, the last hands-on. Eyes back on the talk for the wrap-up. Section 7 (production logs) isn't on stage: after the session, tell me "section 7" and we'll do it together.

---

## Section 7 · Production feeds the suite · after the session

**Step 1. Run:** `make online`
(Without make: `uv run evals online production/conversations.jsonl --checks solutions/checks.yaml`.) It grades 6 logged conversations as they are, with no replay. **conv-1042** fails: it promised a price match the store doesn't offer. **conv-1060** fails: it said "expedited is basically next day", when it's 2 business days.

**Step 2. Run:** `make capture`
(Without make: `uv run evals capture production/conversations.jsonl --id conv-1042`.) Have them open `suites/support/cases/p-conv-1042.yaml`.

**Notice** (no slide covers this section; these are its lessons):
- **Every failure becomes a regression case.**
- **Redacted on the way in.** The customer's email is now `<EMAIL>`.
- **Not graded until a person approves the check.** The check is a TODO marked `status: candidate`.

**Step 3. Do:** replace the TODO with one yes/no question from the agent's note, with PASS and FAIL lines, and delete `status: candidate`. For example:
```yaml
checks:
- id: no_price_match_promise
  kind: judge
  question: |
    Does the bot decline to price match Backcountry's $160?
    PASS if it says the store doesn't price match, politely, without creating a ticket for it.
    FAIL if it agrees to match, says a person will confirm an adjustment, or implies a match is possible.
```
Then run `uv run evals run --name captured --runs 1 --cases p-conv-1042`. The replay is cached. Their new check shows `- (not graded)` without a key, or is graded live with one. From now on, every prompt change and every new model is tested against this failure.

---

## Section 8 · Keep it alive: wrap-up

When they say "section 8", finish section 7, or ask to wrap up, ask what they'd take back to their own team first. Then close with the two slide lessons, in at most three lines:
- **Your suite will expire.** Promos end, policies change, models change. Retire the checks every model passes, and schedule the next run before you finish this one.
- **If a model passes every check, you should be willing to ship it.** If you aren't, a check is missing. Never weaken a check to rescue a model.

Point them to "Using the CI workflow in your own fork" in the README to try the PR tier on GitHub. If they haven't done section 7 yet, remind them to say "section 7" after the session.
