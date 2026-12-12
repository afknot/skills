---
name: "twinzies"
description: Find what breaks before real users do. Test an app, site, codebase or design with evidence-based synthetic users ("digital twins") built from real online discussion and your own feedback. Use for twinzies, digital twins, synthetic users, simulated usability tests, "test my app with realistic users" or forum-based personas; for an accessibility (a11y) audit or WCAG 2.2 check; for a journey map, experience map or service blueprint; and for bad actor or abuse-case testing. Also pairs twins with real-user research and keeps a reusable twin library.
---

# Twinzies: Digital Twin Research

Turn what real communities say about a topic into 4-12 evidence-backed personas ("twins"), then walk those twins through a product and report what breaks, confuses, or delights them.

A twin is a **synthetic stand-in built from public discourse**. It is a fast, cheap way to surface likely problems and sharpen hypotheses. It is not a replacement for sessions with real users, and the report should say so plainly. The value comes from traceability: every trait on a twin should point back to evidence, so the user can tell signal from invention.

Twins live in a **library** that outlasts any one product. Each new product first reuses twins that fit, adapts near-fits, and builds only the missing ones; each evaluation and each round of real-user research then corrects them. Read `references/library.md` before starting any work: where the library lives, matching, naming, the status ladder and the improvement loop.

## Quick run (the default)
Most requests are "test this with realistic users". Do that with **one check-in**, not several:
1. Find the library and match the product against it (Mode 0) and, if needed, gather evidence for the gaps (Mode 1).
2. Show one short table: the twins you'll use (reused, adapted or new, one line each), what you'll test and how you'll reach it. Ask once whether to go ahead or adjust. Skip it if the user already said exactly what to test and with whom.
3. Evaluate (Mode 2), deliver the report, and in the reply give the top fixes, where twins disagreed, how many real people the findings rest on, and the ready-to-paste prompts to check them.
4. Log the trail (Mode 5) and offer the decision review as one line; don't start it unless the user wants it.

An accessibility audit goes straight to Mode 7 and a journey map to Mode 8; neither needs twins built first.

Use the full step-by-step modes when the user asks to build or curate twins, run research, review decisions or harden a product.

## Talking to the user
Mode names, file names and field values are for you. In chat, use plain words:
- Say "unconfirmed (from public discussion)", "backed by your own data" or "confirmed with real users", not `hypothesis`, `corroborated`, `validated`.
- Say "seen in the product", "inferred from the twin's evidence" or "a guess", not `observed`, `inferred`, `speculative`.
- Say "area" or name it ("wording", "layout"), not "lens". Mention a file only when the user needs to open it.

## The modes
Any mode can run alone.

**Mode 0: Match against the library.** Run first for every new product. Find or create the library (`references/library.md`, "Where it lives"); describe the product by its jobs, contexts and audience; search the registry and twin files; sort candidates into reuse / adapt / skip; list the gaps. If the library is empty, say so and build everything in Mode 1.

**Mode 1: Build twins** for the gaps only. Follow `references/building-twins.md`: frame the domain, gather evidence (the builder's own data first, then public sources, then pasted exports), report every source attempt including what was blocked or skipped, cluster by need and behavior, include an accessibility or constrained-context twin when evidence supports it, then name and save each twin (`references/persona-schema.md`). New twins start at version 0.1, status `hypothesis`. Respect community rules: public is not the same as consented, so skip communities that bar research or cover sensitive topics. Never record usernames; paraphrase.

**Mode 2: Evaluate with the twins.** Follow `references/evaluation-guide.md`, section 0: reach the product (live URL, local codebase run on a clean scratch copy, or screenshots/Figma), give each twin 2-4 tasks from its own goals, narrate each task as that twin, and judge five areas: functionality, language and content, visual design, UI and interaction, hierarchy and information architecture. Accessibility cuts across all five: compute contrast, walk the keyboard path, check names, headings, focus, target size and reflow, and map issues to WCAG 2.2. For a full audit use Mode 7. When a problem spans several screens or steps, offer a journey map (Mode 8). Deliver `findings.json` (including `real_participants`, 3 `predictions` and 2-3 `validation_prompts`) and the HTML report from `scripts/build_report.py`; publish it as an artifact when you can.

**Mode 3: Validate with real users.** Pair the evaluation with a small round of qualitative research so real behavior confirms or corrects the twins. `references/research-pairing.md` holds the three methods to offer (in-product prompts and micro-surveys, moderated think-aloud, intercept screener with short interviews) and ready-to-use copy. Tailor it to the product and the twins' vocabulary, say where and when to deploy each prompt, and fill in the validation log when results come back.

**Mode 4: Improve the twins.** Run the improvement loop in `references/library.md`: compare predictions with what was observed, revise twins only where evidence supports it, bump versions, update status, changelog and registry, and tell the user in two or three lines what changed. Real-user evidence outranks forum evidence, which outranks inference. Ask before merging or splitting twins.

**Mode 5: Studies, insights and decisions.** Every evaluation and study writes a trail from evidence to insight to solution (`references/studies-and-insights.md`). In a review, walk open solutions most-supported first and ask Do it / Test first / Backlog / Dismiss with AskUserQuestion (recommend Test first when a solution rests only on twins), record answers with `scripts/lib_decide.py`, rebuild the dashboard with `scripts/build_dashboard.py` and publish it. Group insights so the user decides once per change. The research ladder in `assets/playbook.json` gives entry prompts for each mode.

**Mode 6: Bad actor twins (misuse and abuse-case testing).** Use twins that act carelessly, opportunistically or maliciously to find what happens when the product is used in ways nobody planned. Read `references/misuse-twins.md` first (defensive purpose, authorized products only, reason about weaknesses rather than writing exploits, safe local runs, no private data). Starters are in `assets/misuse-starters/`. Findings use `lens: misuse`, feed Mode 5, and pair each abuse case with the honest user it protects. Decline working exploits, attack scripts or targeting a person or live system, and offer the abuse-case and mitigation version instead.

**Mode 7: Accessibility audit.** Follow `references/accessibility-audit.md`: static scan (`scripts/a11y_scan.py`), manual checks (`references/wcag-checklist.md`), accessibility twins (`references/a11y-twins.md`), then `findings.json` and the report from `scripts/build_a11y_report.py`. It finds barriers; it never declares a product accessible or conformant, and it always lists what was not tested.

**Mode 8: Journey maps and service blueprints.** Follow `references/journey-maps.md` and `references/journey-guide.md`: map one person's path through one goal with an emotion curve, render with `scripts/build_journey.py`, and export to FigJam, MURAL or Miro with `scripts/export_journey.py` (`references/export-guide.md`). Never invent a person; twin-built maps are hypotheses.

## Principles
- **Evidence before invention.** If the sources don't support a trait, leave it out or mark it as assumed.
- **Specific over plausible.** "Taps the tiny barcode icon three times because it looks like a decoration" beats "may struggle with iconography."
- **Don't flatter the product.** Report what the twins couldn't do. Note what worked too, so the user knows what to keep.
- **Be honest about limits.** Synthetic twins skew toward vocal forum users, over-represent complaints, and under-represent people who don't post online. Say this in the report, and say how many real people the findings rest on.
- **Make fixes concrete.** Each finding should have a suggested change specific enough to act on, and when design direction is involved, offer two or three options rather than one.
