import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import projects  # noqa: E402

WINDOWS = {
    "warmup": {"opens": "2026-11-27T00:00:00+08:00", "closes": "2026-11-29T23:59:59+08:00"},
    "contest": {"opens": "2026-12-01T00:00:00+08:00", "closes": "2026-12-07T23:59:59+08:00"},
}


def entry(id, warmup=False, **fields):
    return {"id": id, "name": id.title(), "upstream": f"https://github.com/up/{id}", "tier": "A",
            "features": ["编辑", "导出"], "warmup": warmup, **fields}


def listing(*entries):
    return {**copy.deepcopy(WINDOWS), "projects": list(entries)}


class ProjectsTest(unittest.TestCase):
    def test_projects_page_is_generated_from_the_list(self):
        self.assertEqual(projects.PAGE.read_text(encoding="utf-8"), projects.render(projects.load()),
                         "PROJECTS.md is stale: run python3 projects.py")

    def test_page_lists_each_project_under_its_phase_and_window(self):
        page = projects.render(projects.parse(listing(
            entry("hello", warmup=True, name="Hello | World"), entry("excalidraw", features=["画图", "导出 PNG"]))))
        warmup, contest = page.split("## 热身赛项目")[1].split("## 正式赛项目")
        self.assertIn("2026-11-27 00:00 到 2026-11-29 23:59 (北京时间)", warmup)
        self.assertIn("| `hello` | [Hello \\| World](https://github.com/up/hello) | A | 编辑<br>导出 |", warmup)
        self.assertIn("2026-12-01 00:00 到 2026-12-07 23:59 (北京时间)", contest)
        self.assertIn("| `excalidraw` | [Excalidraw](https://github.com/up/excalidraw) | A | 画图<br>导出 PNG |", contest)
        self.assertNotIn("excalidraw", warmup)

    def test_empty_list_says_names_are_free(self):
        page = projects.render(projects.parse(listing()))
        self.assertIn("项目列表还没公布", page)
        self.assertNotIn("|", page)

    def test_windows_hold_their_ends_in_any_time_zone(self):
        catalog = projects.parse(listing(entry("hello", warmup=True)))
        self.assertIn(projects.moment("2026-11-26T16:00:00Z"), catalog.warmup)
        self.assertIn(projects.moment("2026-12-07T23:59:59+08:00"), catalog.contest)
        self.assertNotIn(projects.moment("2026-11-26T15:59:59Z"), catalog.warmup)
        self.assertNotIn(projects.moment("2026-12-07T16:00:00Z"), catalog.contest)
        self.assertIs(catalog.window(catalog.projects["hello"]), catalog.warmup)

    def test_mistakes_in_the_list_are_refused(self):
        broken = {
            "uppercase id": listing(entry("Excalidraw")),
            "long id": listing(entry("a" * 41)),
            "double hyphen": listing(entry("a--b")),
            "repeated id": listing(entry("notes"), entry("notes", warmup=True)),
            "id inside a longer id": listing(entry("foo-bar"), entry("foo", warmup=True)),
            "missing field": listing({key: value for key, value in entry("notes").items() if key != "warmup"}),
            "warmup as text": listing(entry("notes", warmup="false")),
            "features as text": listing(entry("notes", features="编辑")),
            "feature as number": listing(entry("notes", features=[1])),
            "time without offset": {**listing(), "contest": {"opens": "2026-12-01T00:00:00", "closes": "2026-12-07T23:59:59+08:00"}},
            "window closing first": {**listing(), "warmup": {"opens": "2026-11-29T00:00:00+08:00", "closes": "2026-11-27T00:00:00+08:00"}},
            "max_players 0": {**listing(), "max_players": 0},
            "max_players as text": {**listing(), "max_players": "3"},
            "max_repos not a list": {**listing(), "max_repos": {"from": "2026-12-02T20:00:00+08:00", "limit": 1}},
            "max_repos limit 0": {**listing(), "max_repos": [{"from": "2026-12-02T20:00:00+08:00", "limit": 0}]},
            "max_repos limit as text": {**listing(), "max_repos": [{"from": "2026-12-02T20:00:00+08:00", "limit": "1"}]},
            "max_repos limit as bool": {**listing(), "max_repos": [{"from": "2026-12-02T20:00:00+08:00", "limit": True}]},
            "max_repos without offset": {**listing(), "max_repos": [{"from": "2026-12-02T20:00:00", "limit": 1}]},
            "max_repos out of order": {**listing(), "max_repos": [{"from": "2026-12-04T00:00:00+08:00", "limit": 2},
                                                                    {"from": "2026-12-02T20:00:00+08:00", "limit": 1}]},
            "reserved without until": listing(entry("notes", reserved={"for": "alice"})),
            "reserved until without offset": listing(entry("notes", reserved={"for": "alice", "until": "2026-12-03T20:00:00"})),
            "reserved for a bad login": listing(entry("notes", reserved={"for": "@alice", "until": "2026-12-03T20:00:00+08:00"})),
            "reserved as text": listing(entry("notes", reserved="alice")),
            "reserved warm-up project": listing(entry("notes", warmup=True, reserved={"for": "alice", "until": "2026-12-03T20:00:00+08:00"})),
        }
        for case, data in broken.items():
            with self.subTest(case=case), self.assertRaises(ValueError):
                projects.parse(data)

    def test_ids_that_only_share_a_start_are_accepted(self):
        catalog = projects.parse(listing(entry("foo"), entry("foobar"), entry("bar-foo")))
        self.assertEqual(set(catalog.projects), {"foo", "foobar", "bar-foo"})

    def test_project_fields_are_read(self):
        project = projects.parse(listing(entry("excalidraw", tier="S", features=["画图"]))).projects["excalidraw"]
        self.assertEqual(project, projects.Project("excalidraw", "Excalidraw", "https://github.com/up/excalidraw", "S", ("画图",), False))

    def test_reserved_project_holds_for_its_nominator_until_the_time(self):
        project = projects.parse(listing(entry("notes", reserved={"for": "Alice", "until": "2026-12-03T20:00:00+08:00"}))).projects["notes"]
        until = projects.moment("2026-12-03T20:00:00+08:00")
        self.assertEqual(project.reserved, ("Alice", until))
        self.assertIsNone(project.reserved_against("alice", until - projects.timedelta(seconds=1)), "the nominator, in any case")
        self.assertEqual(project.reserved_against("bob", until - projects.timedelta(seconds=1)), "Alice")
        self.assertIsNone(project.reserved_against("bob", until))
        self.assertIsNone(projects.parse(listing(entry("notes"))).projects["notes"].reserved_against("bob", until))

    def test_max_repos_schedule_gives_the_limit_in_force(self):
        catalog = projects.parse({**listing(entry("notes")), "max_repos": [{"from": "2026-12-02T20:00:00+08:00", "limit": 1},
                                                                          {"from": "2026-12-03T16:00:00Z", "limit": 2}]})
        at = projects.moment
        self.assertIsNone(catalog.max_repos_at(at("2026-12-02T19:59:59+08:00")))
        self.assertEqual(catalog.max_repos_at(at("2026-12-02T20:00:00+08:00")), 1)
        self.assertEqual(catalog.max_repos_at(at("2026-12-03T23:59:59+08:00")), 1)
        self.assertEqual(catalog.max_repos_at(at("2026-12-04T00:00:00+08:00")), 2)
        self.assertIsNone(projects.parse(listing(entry("notes"))).max_repos_at(at("2026-12-04T00:00:00+08:00")))
        page = projects.render(catalog)
        self.assertIn("每人同时最多领着: 2026-12-02 20:00 起 1 个, 2026-12-04 00:00 起 2 个 (北京时间).", page.split("## 正式赛项目")[1])

    def test_page_shows_who_a_project_is_reserved_for_and_until_when(self):
        page = projects.render(projects.parse(listing(entry("notes", reserved={"for": "alice", "until": "2026-12-03T12:00:00Z"}))))
        self.assertIn("| `notes` | [Notes](https://github.com/up/notes)<br>提名人 @alice 优先领, 到 2026-12-03 20:00 (北京时间) | A |", page)


if __name__ == "__main__":
    unittest.main()
