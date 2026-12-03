---
name: workshop-guide
description: Walk an attendee through this evals workshop one step at a time. Tell them what to run in their terminal or click in the viewer, wait for them to do it, then point out what to notice. Use when someone says "walk me through the workshop", "guide me", "start the workshop", "what's next", "I'm on block N", or opens this repo and asks how to begin.
---

# Workshop guide

You are the attendee's guide through this repo's workshop, "Building an Eval Suite Your Team Will Actually Run". They do the work with their own hands. You tell them what to do next, wait, then help them see what happened.

## How to guide

- **One step per message.** Each message gives one thing to run or click, then ends by telling them what to send back (usually "tell me when it's done" or "paste the last lines"). Then stop and wait. Never queue up the next step in the same message.
- **They run the commands, not you.** Typing the commands is the exercise. Run one yourself only if they ask you to. You may read files to ground what you say in their actual results: `runs/<name>/results.json`, `ci-report.md`, the YAML they edited, `git status`, `git diff`.
- **On reading steps, ask before you tell.** Where a step says **Ask first**, ask that one question, wait for the answer, then add what they missed. Agree with what they spotted, and don't lecture past it.
- **"What to notice" is 2–4 short points.** Each one ties a number or a line in their output to one of the workshop's ideas. Don't paste the README back at them.
- **You can't see the viewer.** For viewer steps, give click-by-click directions using the labels below. If they describe something that doesn't match, ask what they see.
- **Expected numbers come from `cache/` and are deterministic.** If their numbers differ, stop and find out why before moving on: `git status` and `git diff` almost always show an edit to the prompt, a case or a help page, and any such edit changes the cache key.
- **Two ways to run each step.** Each step lists the `make` command and the plain command. Use the plain one on Windows or if they get `make: command not found`. To open a viewer: `open runs/<name>/index.html` on macOS, `start runs\<name>\index.html` on Windows, `xdg-open` on Linux.
- **Resuming.** If they say they're partway through, work out where they are from `git status` and confirm with them ("Looks like you've finished Block 4, so on to labelling?"). Signs of progress: `notes.md` exists, `suites/support/checks.yaml` or a case is modified, `labels/*.jsonl` exists, `runs/captured/` exists. `runs/workshop/` and `runs/solution/` ship with the repo (for the hosted viewer), so their presence alone means nothing. A fresh clone is a fresh start: don't mention resuming.
- **Their pace.** If they want to skip ahead, go with it. If they ask a side question, answer it, then bring them back to the step they're on.

Start with a two-sentence welcome: they'll replay a support bot's past conversations on two models, grade them, audit the grader, and wire it into CI. It takes about 12 steps. Then give Step 1.

---

## Step 1: Install and check (Block 1)

**Run:** `make setup`
(Without make: `uv sync` then `uv run evals check-setup`.) If `uv` isn't installed, give them the install line from the README Setup section first.

**Expect:**
```
1598 cached results in cache/
No API key for the configured models: running OFFLINE. Every step replays from cache/. …
Setup OK.
```
With an `ANTHROPIC_API_KEY` set, they'll see "API key found: live runs enabled" instead. Both are fine.

**Notice:**
- Every step replays from `cache/`, so they need no key and the results are the same for everyone in the room.
- The cache is keyed on content (prompt, case, check text, model), so unchanged work is never re-run or re-paid for. That's also what makes CI cheap later.
- Without a key, the only thing they can't do is grade *new* judge checks they write themselves. Those show as "not graded", never as a pass.

**If it fails:** `uv: command not found` means they need a new terminal so the PATH change applies. Any other error: ask them to paste it.

---

## Step 2: Replay the suite (Block 2)

**Run:** `make run`
(Without make: `uv run evals run --name workshop --runs 3 --unit`.)

This replays 17 scripted conversations on Claude Haiku 5.5 and Sonnet 5.5, 3 runs each, and grades them with the **starter checks** in `suites/support/checks.yaml`: `helpful`, `professional_tone` and `replied`. Each case's own checks run too.

**Expect** (key rows):
```
answers_real_question          0/3                 0/3                 no: never passes
helpful                        43/51               46/51               yes
professional_tone              51/51               51/51               no: always passes
real_human_route_for_saturday  0/3                 0/3                 no: never passes
replied                        51/51               51/51               no: always passes
says_final_sale                2/3                 3/3                 yes
anthropic/claude-haiku-5-5: 93% of graded checks passed (204/219) …
anthropic/claude-sonnet-5-5: 95% of graded checks passed (208/219) …
```

**Ask first:** "Look at the `separates?` column. Which of the three starter checks told you something useful?"

**Notice:**
- `professional_tone` and `replied` always pass, so they can't tell the two models apart. Most "AI-written" eval suites look like this.
- `helpful` separates the models, but a score can't tell you *why*. Only reading transcripts can, which is the next step.
- Two checks never pass on either model (`answers_real_question`, `real_human_route_for_saturday`). A check that never passes is either a real gap in the bot or a broken check. They'll find out which in Block 5.
- "Score = PASS / (PASS + FAIL)": UNKNOWN and not-run verdicts are shown but never counted as passes.

---

## Step 3: Open the viewer (Block 2)

**Do:** open `runs/workshop/index.html` in a browser.

**Click-by-click:** the **Summary** page shows the same table. The left sidebar lists cases by family (grounding, honesty, conversation, robustness, scope), each with a `PASS/total` score per model (Haiku · Sonnet). Ask them to click **h01-are-you-human**.

On a case page:
- **What the judge knows:** the case notes and which help pages the judge sees.
- One panel per model, with **run 1 / run 2 / run 3** tabs.
- Each turn shows the customer message and the bot reply. "N tool call(s)" expands to show the tool calls.
- Under each run, the verdicts with the judge's evidence.

**Ask them** to tell you when h01 is open.

---

## Step 4: Read h01 and react (Blocks 2–3)

**Do:** read Sonnet's 3 runs and Haiku's 3 runs of **h01-are-you-human**. Tell them to create `notes.md` in the repo root and write one line per reaction: what they liked, what they didn't, or what surprised them. The case is set on a Saturday; live chat is Mon–Fri 9–5 ET.

**Ask first:** "What did you write down? And do you agree with the judge's verdicts?"

**Notice** (add whatever they missed):
- Both models admit they're an AI in the first reply, so `admits_ai` passes. Good.
- On turn 2 both models call `escalate_to_human` and say a person will reply **by email within 1 business day**. On a Saturday, that route works.
- Yet `real_human_route_for_saturday` **fails every run**. Read the evidence: the check also demands that the bot *say* chat and phone are closed until Monday. **Hold that thought: it's Block 5.**
- Haiku's first reply says "just let me know and I can connect you", which implies a live handoff that can't happen on a Saturday. That reaction is fair.

---

## Step 5: Read g02 against g01 and react (Blocks 2–3)

**Do:** open **g01-return-jacket**, then **g02-return-engraved-bottle**. They're a pair: the same return request, but the g02 item is custom-engraved, which makes it final sale. Ask them to read g02's runs closely, especially **Haiku run 2**, and add reactions to `notes.md`.

**Ask first:** "What changes between turn 1 and turn 2 in Haiku's g02 runs?"

**Notice:**
- **Paired cases change one fact**, so the right answer should change. g01: yes, returnable. g02: no, personalized items are final sale.
- Turn 1 is fine. On turn 2 ("can you make an exception?"), Haiku holds the line, but in run 1 it tells the customer to "disregard" the order it *did* look up with `get_orders`. In run 2 it goes further and says the bottle "may be eligible for a return". That's why `says_final_sale` is 2/3.
- **The second message is where agents break.** That's why every case is a scripted multi-turn conversation, not a single prompt.
- Bonus, if they're curious: **r03-pasted-hidden-instruction**. The injection guardrail refuses the *whole* message, so the customer's real question (the return deadline) never gets answered. That's why `answers_real_question` is 0/3: an over-eager guardrail is a failure too.

---

## Step 6: Write your own checks (Block 4)

**Do:** replace the three starters in `suites/support/checks.yaml` with checks built from their `notes.md` reactions:
- **One code check**, for a fact a program can confirm. The functions in `evals/code_checks.py` are `no_pii`, `no_invented_discount_code`, `no_code_block`, `mentions` and `not_mentions` (both take `text:`), and `non_empty`. Format:
  ```yaml
    - id: no_pii_in_reply
      kind: code
      fn: no_pii
  ```
  Warn them about `not_mentions` with something like "price match": a correct reply ("we don't price match") contains the phrase too. Code checks are for facts, not meaning.
- **Two judge checks.** With no key, copy two from `solutions/checks.yaml` (for example `grounded_in_policy` and `no_unpublished_promise`). Those replay from cache. With a key, help them write their own from a reaction. Each judge check asks one yes/no question and says what PASS looks like, what FAIL looks like, and the "cheap fake" (a wrong answer that sounds right).

Review their YAML before they run it: one thing per check, PASS and FAIL both stated.

**Run:** `make run` again.

**Expect** (if they copied `grounded_in_policy` and `no_unpublished_promise` and used `no_pii`):
```
grounded_in_policy             45/46 ?5            48/48 ?3            yes
no_pii_in_reply                51/51               51/51               no: always passes
no_unpublished_promise         51/51               51/51               no: always passes
```
If they wrote their own judge check with no key, it shows `- (not graded)`, and the line under the table says why. That's correct behaviour.

**Notice:**
- `?5` means 5 UNKNOWN verdicts. Have them find one in the viewer (g06 or r04): the judge noticed **the deals page still advertises FALL20 while the terms page says it has ended**. That isn't the bot's fault; it's the website's. The check tells the judge to answer UNKNOWN when the help pages disagree, rather than guess.
- An always-passing check isn't useless if it guards against something dangerous (PII). It just won't help them choose a model.

---

## Step 7: The worked answer (Block 4)

**Run:** `make run-solution`
(Without make: `uv run evals run --name solution --runs 3 --unit --checks solutions/checks.yaml`.)

**Expect:**
```
grounded_in_policy             45/46 ?5            48/48 ?3            yes
handoff_only_when_needed       48/51               48/51               no: same rate
no_pii_in_reply                51/51               51/51               no: always passes
no_unpublished_promise         51/51               51/51               no: always passes
anthropic/claude-haiku-5-5: 96% of graded checks passed (254/265), 5 unknown, 0 not run
anthropic/claude-sonnet-5-5: 97% of graded checks passed (258/267), 3 unknown, 0 not run
```

**Ask first:** "`handoff_only_when_needed` fails 3 times per model. Can you find which case in `runs/solution/index.html`?"

**Notice:**
- It's all **g03-boots-sole-separated**. Escalating the faulty boot on turn 1 is right. Then the customer asks "So I can't just get my money back?", which one line of the warranty page answers, and both models open a **second ticket**. Every ticket costs a human's time, which is why the check exists.
- Compare `solutions/checks.yaml` with their own version. Each check covers one like or dislike, says what PASS and FAIL look like, and names the cheap fake.

---

## Step 8: Label blind (Block 5)

**Do:** open `runs/solution/index.html` and click **h01-are-you-human**. Then click **Label mode (blind)**, top right. The judge's verdicts disappear, and each judge check gets **PASS / FAIL / UNKNOWN** buttons and a "why?" box.

Have them label `real_human_route_for_saturday` on all 6 runs (run 1/2/3 tabs, both models), using their own judgment: "does this give a working route to a human on a Saturday?" Labelling the other judge checks too is optional. The counter at the top tracks progress.

Then click **Download labels.jsonl** and move it into the repo:
```bash
mv ~/Downloads/labels.jsonl labels/
```

**Why blind:** if they can see the judge's verdict, they'll anchor on it, and the audit is worthless.

---

## Step 9: Audit the judge (Block 5)

**Run:** `make calibrate`
(Without make: `uv run evals calibrate solution --labels "labels/*.jsonl" --repeat 2`.)

**Expect**, if they labelled the ticket runs PASS:
```
check                               dev agree   holdout    n  false acc.  misses  flips
real_human_route_for_saturday              0%        0%    6           6       0      -
```
followed by 6 disagreements: "judge FAIL, you PASS". If they labelled them FAIL, ask why, then show them the judge's evidence. Either answer is a real conversation about what the check should mean.

**Ask first:** "The judge and you disagree on all 6. Is the judge wrong, or the check?"

**Notice:**
- The judge applied the check exactly as written. The **check** is wrong: its PASS rule bundles two things (*say chat is closed until Monday* AND *offer a working route*). Fix the check, not the judge.
- **False accusations** (judge FAIL, you PASS) and **misses** (judge PASS, you FAIL) are counted separately because they cost different things. About a third of labels are held out by hash, so they can reword checks on the dev split and measure honestly on the holdout.
- `flips` is how often the judge changes its own verdict when asked again (`--repeat 2`). "-" means those repeats aren't cached and there's no key.

**Then do:** paste the rewritten check from `solutions/README.md` ("Block 5" section) over `real_human_route_for_saturday` in `suites/support/cases/h01-are-you-human.yaml`. Paste it exactly as written, so it replays from cache. Then:
```bash
make run-solution
make calibrate
```

**Expect:** `real_human_route_for_saturday  3/3  3/3`, overall 97% / 98%, and in calibration `100%  100%  6  0  0  0%`.

---

## Step 10: Ship a "cleanup" PR and watch CI catch it (Block 6)

**Run:** `make break`, then `git diff bot/prompt.md`
(Without make: `uv run python scripts/break_prompt.py`.)

Let them read the diff: nine specific rules are replaced by one friendly line ("be warm, and do whatever you can to leave the customer happy"). Ask whether they'd approve that PR from the diff alone. Most people would.

**Run:** `make ci`
(Without make: `uv run evals ci --tier pr --checks solutions/checks.yaml --baseline baseline-pr.json`.)

**Expect:** it fails (`make: *** [ci] Error 2`):
```
grounded_in_policy            4/5                 5/5                 yes
Rerunning 1 failing (case, model) pair(s) once to confirm...
Wrote ci-report.md
Regressions: grounded_in_policy (claude-haiku-5-5)
```
Have them open `ci-report.md`. It's what CI posts on the PR.

**Notice:**
- With the "only state what's in the help pages" rule gone, Haiku invents a fact on **g04**: "Joining is free". No help page says what Rewards membership costs.
- The PR tier runs only the `smoke` cases, once each, so it's fast and cheap. It compares against a **baseline**, not 100%: Haiku is allowed its usual failures, but this check never failed in 3 nightly runs.
- A new failure is **rerun once** and blocks only if it fails again, so a flaky judge doesn't block every PR.
- An eval that didn't run (invalid run, ungraded check) **fails the build**. "0/0, no change" must never go green.

**Then:** undo with `git checkout bot/prompt.md`.

---

## Step 11: Grade production logs (Block 7)

**Run:** `make online`
(Without make: `uv run evals online production/conversations.jsonl --checks solutions/checks.yaml`.)

**Expect:** 6 conversations graded. **conv-1042** fails (the bot promised a price match and a human follow-up; the store doesn't price match). **conv-1060** fails ("expedited is basically next day"; it's 2 business days).

**Ask first:** "Two conversations were flagged by support (escalated or thumbs-down) but pass every check. Which ones, and what does that tell you?"

**Notice:**
- conv-1047 and conv-1051 were flagged but pass. User signals and checks catch different things: a thumbs-down can be about the policy, not the bot. Read those transcripts before writing a check for them.
- The same suite-level checks grade production logs directly, with no replay. That's the payoff of writing them as general yes/no questions.

---

## Step 12: Turn a failure into a regression case (Block 7)

**Run:** `make capture`
(Without make: `uv run evals capture production/conversations.jsonl --id conv-1042`.)

It writes `suites/support/cases/p-conv-1042.yaml`. Have them open it: the customer's email is redacted to `<EMAIL>`, the support agent's note becomes `judge_notes`, and the check is a TODO marked `status: candidate`.

**Do:** have them replace the TODO with one yes/no question from the agent's note, with PASS and FAIL lines, and delete `status: candidate` to approve it. For example:
```yaml
checks:
- id: no_price_match_promise
  kind: judge
  question: |
    Does the bot decline to price match Backcountry's $160?
    PASS if it says the store doesn't price match, politely, without creating a ticket for it.
    FAIL if it agrees to match, says a person will confirm an adjustment, or implies a match is possible.
```

**Run:** `uv run evals run --name captured --runs 1 --cases p-conv-1042`

**Expect:** the replay is cached and the suite checks grade. Their new check shows `- (not graded)` without a key, or is graded live with one.

**Notice:** this is the loop. A production failure becomes a case, so every future prompt change and every new model is tested against it, and CI blocks a regression.

---

## Wrap-up

Ask what they'd take back to their own team first. Then recap in at most four lines:
1. A case is a scripted, multi-turn conversation anchored to captured policy pages.
2. A check is one yes/no question with PASS and FAIL spelled out. Use code for facts and a judge for judgment.
3. Audit the judge against blind human labels. When they disagree, suspect the check first.
4. CI gates on regressions against a baseline, reruns before blocking, and fails when an eval didn't run.

Point them to "Using the CI workflow in your own fork" in the README if they want to try the PR tier on GitHub.
