# Building twins (Mode 1 in detail)

Build only what Mode 0 found missing, scoped to the gap, rather than a full set from scratch.

## 1. Frame the domain
Confirm in one or two lines: the topic (e.g. "physical media collectors who organize DVDs, Blu-rays, vinyl, games"), the product category the twins will be testing, and how many twins (default 6 in total for the product, range 4-12, counting reused ones). If the user already stated these, don't re-ask.

## 2. Gather evidence
Evidence comes from three kinds of source, and the first is the strongest, so ask for it up front: **the builder's own first-party data** (feedback-widget messages, support email, interview notes, analytics summaries, app-store or community comments about their product); **public discourse** (below); and **material the user pastes or exports**. Weight first-party evidence highest when clustering and mark it as such in the evidence log.

Use whatever web search and page-reading tools the session has (for example WebSearch, WebFetch, a fetch agent or a browser), and read anything the user pastes or attaches. App store reviews (Apple App Store and Google Play) are a core public source for the builder's own app and for competitors; read `app-store-reviews.md` for how to get them legitimately, how to weight them and how to log them (`scripts/parse_reviews.py` cleans pasted or exported reviews). Facebook groups are login-gated and X/Threads are mostly blocked to crawlers, so say so up front and invite the user to paste or export threads from those if they matter. Don't try to bypass login walls or blocks.

Aim for breadth before depth: several communities, and both complaint-heavy threads ("how do you track your collection?", "I gave up on my spreadsheet") and enthusiasm-heavy threads (show-and-tell, recommendations). Look especially for:
- Jobs people are trying to do, and the workarounds they use today
- Complaints about existing tools, with the exact feature or moment that failed
- Vocabulary: what they call things (a "backlog", "sealed", "variants", "region lock")
- Device, skill, and accessibility context mentioned in passing
- Disagreements between sub-groups, because those become separate twins
- Store-review patterns: the moment a task failed, the app version and date, and whether Android and iOS users differ

### Report your source attempts
Before clustering, write a short source report in the evidence log and show it to the user: for each community you tried (Reddit, each forum, app stores, Facebook, X, Threads, blogs), say what you searched, what you could read (count of threads or reviews), what was blocked or empty and why (robots rules, login wall, search returned only titles), what you skipped because of the community's rules, and what you used instead. Never write "nothing found on Reddit" or similar. A blocked or unreadable source is a gap in access, not an absence of discussion, so say "I could not read Reddit threads (blocked or only titles surfaced)". Then offer the ways to close the gap: the user pastes or exports threads (Reddit's `.json` view of a thread, copied comments), runs `scripts/fetch_reddit.py` with their own Reddit API credentials, or connects a social-listening tool they have rights to. Keep twins that lean on a gap at `thin` or `assumed` and say which source would firm them up.

Keep an evidence log as you go: source URL, community, rough date, and a one-line paraphrase of the point. Collect enough that each twin can cite at least 3 distinct pieces of evidence. If searches come back thin, say so and build fewer, better-supported twins rather than padding.

## 3. Cluster into twins
Group the evidence by *need and behavior*, not demographics. Two collectors of the same age can want opposite things; a casual and a completionist with the same hobby usually do. Make the twins different enough that a finding which affects one wouldn't automatically affect the rest. Include at least one twin with an accessibility need or constrained context (low vision, one-handed mobile use, slow connection, dyslexia, older device) when the evidence supports it, because accessibility problems are easy to miss with only "typical" users. Mark that support level honestly.

Read `persona-schema.md` for the fields every twin carries and the file format.

## 4. Name and save the twins
Give each twin a stable id and a display name (invented first name plus a nickname for what they do; rules in `library.md`, "Naming"). Write one markdown file per twin into `twinzies-library/twins/<id>.md`, add the evidence to `twinzies-library/evidence/<domain>.md`, add a row to `registry.md`, and add a changelog entry. New twins start at version 0.1 with status `hypothesis`. Reusable files matter: the user will re-run tests on the same twins after changing their product, and on other products.

Show the user a short summary table of the working set (name, one-line archetype, top need, how well it is supported, and whether it was reused, adapted or new) and invite adjustments before testing starts. A few options for how to split or merge twins is better than a single take-it-or-leave-it set. In a quick run this table is part of the single check-in (SKILL.md, "Quick run").

## Privacy, quoting and community rules
- Describe people in aggregate. Never include usernames, profile links, or anything that could identify a specific poster, and don't build a twin around one individual.
- Paraphrase rather than quote; if a short phrase is truly characteristic, keep it under 15 words and cite only the community, not the author. Paraphrases can still be searched back to a poster, so reword rather than lightly edit.
- **Public is not the same as consented.** Before reading a community, check its rules or pinned posts where you can. Skip communities whose rules bar research, surveys or data collection, and communities about health, crisis, abuse, addiction or other sensitive topics, unless the user says they have the moderators' permission. Record each skip in the source report.
- Skip content from private groups unless the user pasted it themselves, and tell them to remove names first.
