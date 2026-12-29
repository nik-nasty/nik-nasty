"""Counts lines of real code per language across my own repositories.

Pictures and fonts embedded in pages are stripped out, CSS and JavaScript inside
HTML pages count as CSS and JavaScript, only the newest _vN of a file counts,
and identical files count once. Repo names are never printed, because the logs
of a public repository are public.
"""
import collections, hashlib, io, json, os, re, tarfile, urllib.request

LOGIN = "nik-nasty"
SKIP = {"pi-website-backup-"}                       # a backup, not code I maintain
COPIES = {"gohighlevel-mcp": "ghl-mcp"}             # public copy: skip it when the original is counted
EXT = {".py": "Python", ".ts": "TypeScript", ".tsx": "TypeScript", ".js": "JavaScript",
       ".mjs": "JavaScript", ".css": "CSS", ".html": "HTML"}
SAVED = "data/languages.json"


def api(path, token):
    req = urllib.request.Request("https://api.github.com" + path, headers={
        "Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"})
    return urllib.request.urlopen(req, timeout=300)


def lines(s):
    return sum(1 for l in s.splitlines() if l.strip())


def count_files(files, tot, seen):
    """files: list of (path, read function)"""
    newest = {}
    for path, read in files:
        ext = os.path.splitext(path)[1].lower()
        if ext not in EXT or ".min." in path or "node_modules/" in path or "vendor/" in path:
            continue
        m = re.match(r"(.*?)[_-]v(\d+)(\.\w+)$", path)
        key, v = ((m[1], m[3]), int(m[2])) if m else (path, 0)
        if key not in newest or v > newest[key][0]:
            newest[key] = (v, ext, read)
    for _, ext, read in newest.values():
        s = read().decode("utf-8", "ignore")
        s = re.sub(r"data:[\w/+.;=-]+,[A-Za-z0-9+/=%\s]{200,}", "", s)
        h = hashlib.sha256(s.encode()).hexdigest()
        if h in seen:
            continue
        seen.add(h)
        if ext == ".html":
            for tag, lang in (("style", "CSS"), ("script", "JavaScript")):
                tot[lang] += sum(lines(b) for b in re.findall(rf"<{tag}[^>]*>(.*?)</{tag}>", s, re.S | re.I))
            s = re.sub(r"<(style|script)[^>]*>.*?</\1>", "", s, flags=re.S | re.I)
        tot[EXT[ext]] += lines(s)


def fresh(token):
    repos = json.load(api("/user/repos?affiliation=owner&per_page=100", token))
    names = {r["name"] for r in repos if r["owner"]["login"] == LOGIN and not r["fork"]} - SKIP
    tot, seen, done = collections.Counter(), set(), set()
    for name in sorted(names, key=lambda n: n in COPIES):   # originals before copies
        if COPIES.get(name) in done:
            continue
        try:
            blob = api(f"/repos/{LOGIN}/{name}/tarball", token).read()
            with tarfile.open(fileobj=io.BytesIO(blob)) as t:
                count_files([(m.name.split("/", 1)[-1], lambda m=m: t.extractfile(m).read())
                             for m in t.getmembers() if m.isfile()], tot, seen)
            done.add(name)
        except Exception as e:
            print(f"one repository could not be read ({type(e).__name__})")
    return {"repos": len(done), "languages": dict(tot.most_common())}


def languages(token):
    saved = json.load(open(SAVED))
    try:
        new = fresh(token)
    except Exception as e:
        print(f"language count skipped ({type(e).__name__}), using the last good one")
        return saved
    if new["repos"] < saved["repos"]:
        print(f"only {new['repos']} repositories readable, keeping the last count from {saved['repos']}")
        return saved
    with open(SAVED, "w") as f:
        json.dump(new, f, indent=1)
        f.write("\n")
    return new
