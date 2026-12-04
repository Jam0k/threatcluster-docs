#!/usr/bin/env python3
"""Rebuild this repo from threatcluster.io's own Markdown pages.

Every docs page on threatcluster.io answers at its own path plus `.md`, rendered from the
same source as the HTML page, so nothing here is written by hand except README.md and
this script. Run it, read the diff, commit.

    python3 scripts/sync.py            # fetch everything, update CHANGELOG.md
    python3 scripts/sync.py --dry-run  # list what would change

Standard library only. Pages are discovered from the sitemap, so a new guide or
integration appears on the next run and a removed one is deleted here.
"""
import argparse, hashlib, json, re, sys, urllib.request
from datetime import date
from pathlib import Path

SITE = "https://threatcluster.io"
ROOT = Path(__file__).resolve().parent.parent
UA = "threatcluster-docs-sync/1.0"
# path pattern -> folder in this repo. Order matters: first match wins.
SECTIONS = [
    (r"^/guides/[a-z0-9-]+$", "guides"),
    (r"^/integrations/[a-z0-9-]+$", "integrations"),
    (r"^/build/[a-z0-9-]+$", "scripts-and-examples"),
    (r"^/get-started/[a-z0-9-]+$", "get-started"),
    (r"^/docs/[a-z0-9-]+$", "docs"),
    (r"^/about/api-reference/[a-z0-9-]+$", "api/reference"),
    (r"^/(api|pricing|cli|formats|feeds|guides|integrations|build|get-started)$", "overview"),
]
EXTRA = ["/about/api-reference"]  # the reference index is not in the sitemap
TAGS = ["threats", "entities", "iocs", "darkweb", "vulnerabilities", "ai", "feeds", "alerts",
        "compliance", "assets", "monitoring", "mssp", "stats", "account"]
MANAGED = ["guides", "integrations", "scripts-and-examples", "get-started", "docs", "api", "overview"]


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/markdown, application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.status, r.headers.get("content-type", ""), r.read()


def target(path):
    for pat, folder in SECTIONS:
        if re.match(pat, path):
            name = path.rstrip("/").split("/")[-1]
            return Path(folder) / f"{name}.md"
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    _, _, sm = get(f"{SITE}/sitemap.xml")
    paths = [u.replace(SITE, "").rstrip("/") for u in re.findall(r"<loc>([^<]+)</loc>", sm.decode())]
    paths += EXTRA + [f"/about/api-reference/{t}" for t in TAGS]
    files = {}
    for p in dict.fromkeys(paths):
        t = Path("api/reference/index.md") if p == "/about/api-reference" else target(p)
        if not t:
            continue
        try:
            status, ctype, body = get(f"{SITE}{p}.md")
        except Exception as e:
            print(f"skip {p}: {e}", file=sys.stderr)
            continue
        if status == 200 and ctype.startswith("text/markdown"):
            files[t] = body
    status, _, spec = get(f"{SITE}/api/public/v1/openapi.json")
    files[Path("api/openapi.json")] = json.dumps(json.loads(spec), indent=1, sort_keys=False).encode() + b"\n"

    old = {f.relative_to(ROOT): f.read_bytes() for d in MANAGED if (ROOT / d).exists() for f in (ROOT / d).rglob("*") if f.is_file()}
    added = sorted(str(f) for f in files if f not in old)
    changed = sorted(str(f) for f in files if f in old and hashlib.sha1(old[f]).digest() != hashlib.sha1(files[f]).digest())
    removed = sorted(str(f) for f in old if f not in files)
    print(f"{len(files)} files: {len(added)} added, {len(changed)} changed, {len(removed)} removed")
    if a.dry_run or not (added or changed or removed):
        return
    for f, body in files.items():
        (ROOT / f).parent.mkdir(parents=True, exist_ok=True)
        (ROOT / f).write_bytes(body)
    for f in removed:
        (ROOT / f).unlink()
    log = ROOT / "CHANGELOG.md"
    prev = log.read_text() if log.exists() else "# Changelog\n\nWhat changed in these docs on each sync from threatcluster.io.\n"
    head, _, rest = prev.partition("\n## ")
    entry = [f"## {date.today().isoformat()}", ""]
    for label, items in (("Added", added), ("Changed", changed), ("Removed", removed)):
        if items:
            entry.append(f"{label}: " + ", ".join(f"`{i}`" for i in items))
            entry.append("")
    log.write_text(head.rstrip() + "\n\n" + "\n".join(entry) + ("\n## " + rest if rest else ""))


if __name__ == "__main__":
    main()
