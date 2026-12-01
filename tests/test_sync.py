import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import projects  # noqa: E402
import sync_site  # noqa: E402
from test_projects import entry, listing  # noqa: E402


def site_project(id, tier="B", features=("编辑", "导出")):
    return {"id": id, "name": {"en": id.title(), "zh-CN": id}, "repo": f"up/{id}", "upstream": f"https://github.com/up/{id}",
            "tier": tier, "score": 5, "features": [{"en": f"{f} (en)", "zh-CN": f} for f in features]}


def site(*ids):
    return {"event": "star-hunter", "projects": [site_project(id) for id in ids]}


def current(*entries):
    data = listing(*entries)
    data["max_repos"] = [{"from": "2026-12-02T20:00:00+08:00", "limit": 1}]
    return data


class SyncTest(unittest.TestCase):
    def files(self, data):
        folder = Path(tempfile.mkdtemp())
        list_path, page_path = folder / "projects.json", folder / "PROJECTS.md"
        list_path.write_text(sync_site.text(data), encoding="utf-8")
        page_path.write_text(projects.render(projects.parse(data)), encoding="utf-8")
        return list_path, page_path

    def test_merge_takes_the_sites_projects_and_keeps_what_this_repository_decides(self):
        here = current(entry("notes", reserved={"for": "alice", "until": "2026-12-03T20:00:00+08:00"}), entry("gone"),
                       entry("hello", warmup=True), entry("nominated", reserved={"for": "bob", "until": "2026-12-04T20:00:00+08:00"}))
        new = sync_site.merge(here, site("excalidraw", "notes"))
        self.assertEqual([p["id"] for p in new["projects"]], ["excalidraw", "notes", "hello", "nominated"],
                         "site order; warm-up and a reserved project not on the site yet kept")
        self.assertEqual(new["projects"][0], {"id": "excalidraw", "name": "Excalidraw", "upstream": "https://github.com/up/excalidraw",
                                              "tier": "B", "features": ["编辑", "导出"], "warmup": False})
        self.assertEqual(new["projects"][1]["reserved"], {"for": "alice", "until": "2026-12-03T20:00:00+08:00"})
        self.assertEqual({k: new[k] for k in ("warmup", "contest", "max_repos")}, {k: here[k] for k in ("warmup", "contest", "max_repos")})

    def test_sync_rewrites_both_files_and_says_what_changed(self):
        list_path, page_path = self.files(current(entry("notes"), entry("gone")))
        line = sync_site.sync(list_path=list_path, page_path=page_path, get=lambda url: site("notes", "excalidraw", "obsidian"))
        self.assertEqual(line, "Synced: 2 -> 3 projects; added excalidraw, obsidian; removed gone.")
        written = json.loads(list_path.read_text(encoding="utf-8"))
        self.assertEqual(page_path.read_text(encoding="utf-8"), projects.render(projects.parse(written)))
        self.assertEqual(sync_site.sync(list_path=list_path, page_path=page_path, get=lambda url: site("notes", "excalidraw", "obsidian")),
                         "Unchanged: 3 projects.")

    def test_a_broken_list_is_refused_and_the_files_stay(self):
        here = current(entry("notes"), entry("excalidraw"), entry("obsidian"))
        for case, published in [("empty", site()), ("under half", site("notes")), ("bad id", site("Notes", "excalidraw")),
                                ("id inside another", site("foo", "foo-bar"))]:
            with self.subTest(case=case):
                list_path, page_path = self.files(here)
                before = (list_path.read_text(encoding="utf-8"), page_path.read_text(encoding="utf-8"))
                with self.assertRaises(ValueError):
                    sync_site.sync(list_path=list_path, page_path=page_path, get=lambda url, p=published: copy.deepcopy(p))
                self.assertEqual((list_path.read_text(encoding="utf-8"), page_path.read_text(encoding="utf-8")), before)

    def test_this_repositorys_list_is_written_as_sync_writes_it(self):
        self.assertEqual(projects.LIST.read_text(encoding="utf-8"), sync_site.text(json.loads(projects.LIST.read_text(encoding="utf-8"))),
                         "projects.json in sync's format, so a sync with no change in content leaves it alone")


if __name__ == "__main__":
    unittest.main()
