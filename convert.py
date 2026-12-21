#!/usr/bin/env python3
"""latest_movies.m3u -> movies.json (Movie Capture format). Permanent IDs from 400001."""
import json, os, re, sys
from datetime import datetime, timezone, timedelta
import requests

SRC = "https://raw.githubusercontent.com/srhady/join_telegram_chennal-livesportsplay/refs/heads/main/latest_movies.m3u"
OUT, IDS, ID_START = "movies.json", "movie_ids.json", 400001
BD = timezone(timedelta(hours=6))

def load(fn, d):
    try: return json.load(open(fn, encoding="utf-8"))
    except Exception: return d

def key_of(link):
    return link.split("|")[0].strip().lower()

def main():
    try:
        r = requests.get(SRC, timeout=120); r.raise_for_status(); text = r.text
    except Exception as e: print("source down, keeping old files:", e); return
    old = load(OUT, []); ids = load(IDS, {})
    lines = text.splitlines(); items, seen = [], set()
    for i, ln in enumerate(lines):
        if not ln.startswith("#EXTINF"): continue
        link = next((l.strip() for l in lines[i + 1:i + 4] if l.strip() and not l.startswith("#")), "")
        if not link: continue
        k = key_of(link)
        if k in seen: continue
        seen.add(k)
        logo = (re.search(r'tvg-logo="([^"]*)"', ln) or [None, ""])[1]
        group = (re.search(r'group-title="([^"]*)"', ln) or [None, ""])[1]
        title = ln.rsplit(",", 1)[-1].strip()
        q = (re.search(r"(2160p|1080p|720p|480p|4K)", title + link, re.I) or [None, ""])[1]
        det = [f"Category: {group}"] if group else []
        if q: det.append("Quality: " + q)
        items.append({"title": title, "details": "\n".join(det), "img": logo, "link": link, "k": k})
    if len(items) < max(100, len(ids) // 2): print("too few items, keeping old files"); return
    now = datetime.now(BD); stamp = now.strftime("%d-%b-%Y %I:%M:%S") + now.strftime("%p").lower()
    olddate = {it["id"]: it.get("date", "") for it in old}
    next_id = max([int(v) for v in ids.values()] + [ID_START - 1]) + 1
    for it in reversed(items):                      # oldest (bottom) gets the smaller id
        if it["k"] not in ids: ids[it["k"]] = str(next_id); next_id += 1
    out = []
    for it in items:
        i = ids[it.pop("k")]
        out.append({"id": i, **it, "date": olddate.get(i) or stamp})
    json.dump(out, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(ids, open(IDS, "w", encoding="utf-8"), ensure_ascii=False)
    print(len(out), "movies")

if __name__ == "__main__": main()
