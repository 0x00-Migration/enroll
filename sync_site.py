"""Bring projects.json and PROJECTS.md in line with the list published on the site.

The site (0x00.community) is where the project list is kept; it publishes it as JSON at SITE_LIST_URL. This takes the
site's projects (claim id, English name, upstream, tier, Chinese core features) in the site's order, and keeps what only
this repository decides: the claim windows, the max_repos schedule, each project's reservation for its nominator (kept
even before the site lists the project), and any warm-up projects. A list that fails projects.py's checks, comes back empty or shrinks to under half is refused, and the
files stay as they are. Run by .github/workflows/sync.yml; `python3 sync_site.py` does the same by hand.
"""

import json
import os
import sys
import urllib.request

import projects

SITE_LIST_URL = "https://0x00.community/events/star-hunter/projects.json"
MIN_SHARE = 0.5


def fetch(url, timeout=30):
    request = urllib.request.Request(url, headers={"User-Agent": "enroll-sync", "Accept": "application/json"})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return json.load(response)


def merge(current, site):
    """The projects.json the site's list makes of `current`."""
    held = {project["id"]: project for project in current["projects"]}
    listed = []
    for raw in site["projects"]:
        entry = {"id": raw["id"], "name": raw["name"]["en"], "upstream": raw["upstream"], "tier": raw["tier"],
                 "features": [feature["zh-CN"] for feature in raw["features"]], "warmup": False}
        if "reserved" in held.get(raw["id"], {}):
            entry["reserved"] = held[raw["id"]]["reserved"]
        listed.append(entry)
    ids = {entry["id"] for entry in listed}
    # Warm-up projects live only here; a project reserved for its nominator may be added here before the site lists it.
    listed += [project for project in current["projects"]
               if (project.get("warmup") or "reserved" in project) and project["id"] not in ids]
    return {**{key: value for key, value in current.items() if key != "projects"}, "projects": listed}


def check(current, new):
    """Refuse a list that looks broken rather than replace a working one with it."""
    count, before = len(new["projects"]), len(current["projects"])
    if not count:
        raise ValueError("the site's list is empty; projects.json is left as it is.")
    if count < MIN_SHARE * before:
        raise ValueError(f"the site's list has {count} projects against {before} here, under half; left as it is.")
    return projects.parse(new)


def text(data):
    return json.dumps(data, ensure_ascii=False, indent=2) + "\n"


def sync(url=SITE_LIST_URL, list_path=projects.LIST, page_path=projects.PAGE, get=fetch):
    """Rewrite the two files when the site's list differs; return a line saying what happened."""
    current = json.loads(list_path.read_text(encoding="utf-8"))
    new = merge(current, get(url))
    catalog = check(current, new)
    page = projects.render(catalog)
    if text(new) == list_path.read_text(encoding="utf-8") and page == page_path.read_text(encoding="utf-8"):
        return f"Unchanged: {len(new['projects'])} projects."
    list_path.write_text(text(new), encoding="utf-8")
    page_path.write_text(page, encoding="utf-8")
    added = sorted({p["id"] for p in new["projects"]} - {p["id"] for p in current["projects"]})
    removed = sorted({p["id"] for p in current["projects"]} - {p["id"] for p in new["projects"]})
    return (f"Synced: {len(current['projects'])} -> {len(new['projects'])} projects"
            f"; added {', '.join(added) or 'none'}; removed {', '.join(removed) or 'none'}.")


def main():
    print(sync(os.environ.get("SITE_LIST_URL") or SITE_LIST_URL))
    return 0


if __name__ == "__main__":
    sys.exit(main())
