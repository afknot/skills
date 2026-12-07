#!/usr/bin/env python3
"""Read public Reddit threads as twin evidence, with YOUR OWN Reddit API credentials.

The user runs this themselves, after checking Reddit's current Data API terms and
getting an app approved. The agent never supplies or asks for the credentials.

  export REDDIT_CLIENT_ID=...  REDDIT_CLIENT_SECRET=...
  python fetch_reddit.py "gave up on my spreadsheet" DataHoarder dvdcollection --limit 15 --out-dir reddit-out

Read-only. Before reading a subreddit it fetches the community's rules and skips the
community when they mention research, surveys, studies or data collection, or when the
community is marked adult-only. Pass --include-restricted only if the moderators gave
permission. Output keeps titles, text and top comments with authors removed, and
redacts u/handles, @handles, emails and phone numbers. Paraphrase it into the evidence
log; never paste it verbatim into a twin. Standard library only.
"""
import argparse
import base64
import json
import os
import pathlib
import re
import sys
import time
import urllib.parse
import urllib.request

UA = "twinzies-research/0.2 (read-only research script)"
RESTRICTED = re.compile(r"\b(research|researchers?|surveys?|stud(y|ies)|academic|data collection|scrap(e|ing)|bots?)\b", re.I)
REDACT = [
    (re.compile(r"(?<![\w/])/?u/[\w-]+", re.I), "[user]"),
    (re.compile(r"(?<!\w)@[\w.]{2,}"), "[handle]"),
    (re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"), "[email]"),
    (re.compile(r"\+?\d[\d\s().-]{7,}\d"), "[number]"),
]


def redact(text):
    for rx, sub in REDACT:
        text = rx.sub(sub, text)
    return text


def token():
    try:
        cid, sec = os.environ["REDDIT_CLIENT_ID"], os.environ["REDDIT_CLIENT_SECRET"]
    except KeyError:
        sys.exit("Set REDDIT_CLIENT_ID and REDDIT_CLIENT_SECRET (your own Reddit app) first.")
    req = urllib.request.Request(
        "https://www.reddit.com/api/v1/access_token",
        data=b"grant_type=client_credentials",
        headers={"Authorization": "Basic " + base64.b64encode(f"{cid}:{sec}".encode()).decode(), "User-Agent": UA},
    )
    return json.load(urllib.request.urlopen(req))["access_token"]


def get(tok, path, **q):
    url = "https://oauth.reddit.com" + path + ("?" + urllib.parse.urlencode(q) if q else "")
    req = urllib.request.Request(url, headers={"Authorization": "bearer " + tok, "User-Agent": UA})
    time.sleep(1.1)  # stay well under the rate limit
    return json.load(urllib.request.urlopen(req))


def restriction(tok, sub):
    """Return a reason to skip this community, or None."""
    try:
        about = get(tok, f"/r/{sub}/about")["data"]
        if about.get("over18"):
            return "community is marked adult-only"
        rules = get(tok, f"/r/{sub}/about/rules").get("rules", [])
    except Exception as e:  # unreadable rules: be conservative
        return f"could not read the community's rules ({e.__class__.__name__})"
    for r in rules:
        text = f"{r.get('short_name', '')} {r.get('description', '')}"
        m = RESTRICTED.search(text)
        if m:
            return f"a rule mentions '{m.group(0)}': {r.get('short_name', '').strip()[:80]}"
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("query")
    ap.add_argument("subreddits", nargs="+")
    ap.add_argument("--limit", type=int, default=10, help="posts per subreddit (default 10)")
    ap.add_argument("--comments", type=int, default=6, help="top comments per post (default 6)")
    ap.add_argument("--out-dir", default="reddit-out")
    ap.add_argument("--include-restricted", action="store_true",
                    help="read communities whose rules restrict research (only with moderator permission)")
    a = ap.parse_args()

    tok = token()
    out, report = [f"# Reddit: {a.query}\n"], []
    for sub in a.subreddits:
        why = None if a.include_restricted else restriction(tok, sub)
        if why:
            report.append(f"- r/{sub}: skipped, {why}")
            continue
        res = get(tok, f"/r/{sub}/search", q=a.query, restrict_sr=1, sort="relevance", limit=a.limit)
        posts = res["data"]["children"]
        report.append(f"- r/{sub}: read {len(posts)} posts")
        for child in posts:
            d = child["data"]
            when = time.strftime("%Y-%m", time.gmtime(d["created_utc"]))
            out.append(f"## r/{sub}: {redact(d['title'])}\n(created {when}, score {d['score']})\n\n{redact(d.get('selftext', '')[:1500])}\n")
            try:
                thread = get(tok, f"/comments/{d['id']}", limit=8, depth=1, sort="top")
                for c in thread[1]["data"]["children"][: a.comments]:
                    if c["kind"] == "t1":
                        out.append(f"- {redact(c['data']['body'][:600])}\n")
            except Exception:
                pass
    p = pathlib.Path(a.out_dir)
    p.mkdir(parents=True, exist_ok=True)
    f = p / (re.sub(r"\W+", "_", a.query)[:40] + ".md")
    f.write_text("## Source report\n" + "\n".join(report) + "\n\n" + "\n".join(out), encoding="utf-8")
    print("\n".join(report))
    print("wrote", f)


if __name__ == "__main__":
    main()
