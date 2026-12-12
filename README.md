# Twinzies

**Find what breaks before your users do.**

Twinzies is an agent skill for people building something without a researcher. It reads what real communities say about your topic, turns that into a few "digital twin" users, and walks them through your app, site or design. You get the problems they hit, what to change, and how to check it with real people.

## Install

```bash
npx skills add afknot/twinzies
```

Or as a Claude Code plugin:

```
/plugin marketplace add afknot/twinzies
/plugin install twinzies@twinzies
```

Then ask:

> Test my app with realistic users.

## What you can ask for

| Ask | You get |
| --- | --- |
| "Test my checkout with twinzies" | Twins built from evidence, their tasks, and prioritized findings |
| "Audit this page for accessibility" | WCAG 2.2 findings, fixes, and a list of what was not tested |
| "Map the journey for adding 300 discs" | A journey map with an emotion curve, ready for FigJam, MURAL or Miro |
| "Send in the bad actors" | How careless, cheating or hostile people could misuse your product, and how to stop them |
| "Help me check this with real people" | Screeners, in-product prompts and think-aloud scripts |

![A journey map showing one person's emotion dropping in the middle of cataloguing a disc collection](docs/sample-journey-map.png)

*Illustrative sample with an invented persona. More in [`examples/`](examples/).*

## How it works

1. **Gather evidence** from your own feedback first, then public discussion, then anything you paste in.
2. **Build twins** grouped by need and behavior, not demographics. Each trait points back to evidence.
3. **Test** your product with tasks that come from each twin's goals.
4. **Check** the biggest predictions with real users.
5. **Improve** the twins with what you learn, and reuse them on your next project.

## What it can't do

- **It does not replace real users.** Twins are predictions. Every report says how many real people the findings rest on, which is often none.
- **It leans toward loud people.** Forum users complain more, and people who don't post are missing.
- **It can't certify accessibility.** It finds barriers. It never calls a product conformant.
- **It is not a penetration test.** Bad actor twins reason about weaknesses. They don't write exploits or touch live systems that aren't yours.
- **Its accuracy is not yet measured.** Case studies comparing twin predictions with real testers are planned.

## Research manners

Public is not the same as consented. Twinzies skips communities whose rules bar research, never records usernames, and paraphrases instead of quoting.

## Who made this

Alex Robinson, a designer and researcher with more than 20 years in UX. Consulting at [afk.consulting](https://afk.consulting).

## Contributing

Ideas, bad actor twins and fixes are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

MIT License.
