"""The project list in projects.json, its two claim windows, and the PROJECTS.md page built from them;
also the list's two limits set as repository variables, MAX_REPOS and IDLE_DAYS.

After editing projects.json, run `python3 projects.py` to regenerate PROJECTS.md.
"""

import json
import math
import re
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
LIST = HERE / "projects.json"
PAGE = HERE / "PROJECTS.md"
APP_NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
APP_NAME_MAX = 40
BEIJING = timezone(timedelta(hours=8))
FIELDS = {"id": str, "name": str, "upstream": str, "tier": str, "features": list, "warmup": bool}
GITHUB_LOGIN = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9]|-(?=[A-Za-z0-9])){0,38}")


def moment(text):
    value = datetime.fromisoformat(text)
    if value.tzinfo is None:
        raise ValueError(f"{text} has no UTC offset; write it like 2026-12-01T00:00:00+08:00.")
    return value


@dataclass(frozen=True)
class Window:
    opens: datetime
    closes: datetime

    def __contains__(self, when):
        return self.opens <= when <= self.closes

    def __str__(self):
        ends = (when.astimezone(BEIJING).strftime("%Y-%m-%d %H:%M") for when in (self.opens, self.closes))
        return " 到 ".join(ends) + " (北京时间)"


@dataclass(frozen=True)
class Project:
    id: str
    name: str
    upstream: str
    tier: str
    features: tuple
    warmup: bool
    # A nominated project is held for its nominator for a while after it joins the list: (login, until).
    reserved: tuple = None

    def reserved_against(self, login, when):
        """The nominator holding the project at `when` against `login`, or None when the player may claim it."""
        if self.reserved is None:
            return None
        holder, until = self.reserved
        return holder if when < until and login.lower() != holder.lower() else None


@dataclass(frozen=True)
class Catalog:
    warmup: Window
    contest: Window
    projects: dict
    # The optional "max_repos" of projects.json: ((from, limit), ...) in time order. The limit in force at a claim's time
    # wins over the MAX_REPOS variable, so a limit can change at a set moment (1 before the kick-off, 2 after) unattended.
    limits: tuple = ()
    # The optional "max_players" of projects.json: how many players may hold one contest project at once (1 when unset).
    max_players: int = 1

    def max_repos_at(self, when):
        """The scheduled limit on contest projects held at once at `when`; None before the first entry or with none."""
        held = [limit for start, limit in self.limits if start <= when]
        return held[-1] if held else None

    def window(self, project):
        return self.warmup if project.warmup else self.contest

    def lists(self, warmup):
        """Whether the list names projects of the warm-up, or of the contest; a phase that names none is claimed freely."""
        return any(project.warmup == warmup for project in self.projects.values())


def parse_window(data, key):
    opens, closes = moment(data[key]["opens"]), moment(data[key]["closes"])
    if opens >= closes:
        raise ValueError(f"projects.json: the {key} window does not close after it opens.")
    return Window(opens, closes)


def parse_project(raw):
    for field, kind in FIELDS.items():
        if not isinstance(raw.get(field), kind):
            raise ValueError(f"projects.json: project {raw.get('id')!r} needs {field} as a {kind.__name__}.")
    if not APP_NAME.fullmatch(raw["id"]) or len(raw["id"]) > APP_NAME_MAX:
        raise ValueError(f"projects.json: id {raw['id']!r} must be 1 to {APP_NAME_MAX} lowercase letters, digits or single hyphens.")
    if not all(isinstance(feature, str) for feature in raw["features"]):
        raise ValueError(f"projects.json: the features of {raw['id']!r} must be strings.")
    return Project(raw["id"], raw["name"], raw["upstream"], raw["tier"], tuple(raw["features"]), raw["warmup"], parse_reserved(raw))


def parse_reserved(raw):
    """The optional "reserved": {"for": <nominator's GitHub login>, "until": <time>} of a nominated project."""
    if "reserved" not in raw:
        return None
    reserved = raw["reserved"]
    if not (isinstance(reserved, dict) and set(reserved) == {"for", "until"} and isinstance(reserved["for"], str)
            and isinstance(reserved["until"], str) and GITHUB_LOGIN.fullmatch(reserved["for"])):
        raise ValueError(f"projects.json: reserved of {raw['id']!r} must be {{\"for\": <GitHub login>, \"until\": <time>}}.")
    if raw["warmup"]:
        raise ValueError(f"projects.json: {raw['id']!r} is a warm-up project, which anyone may claim; it cannot be reserved.")
    return reserved["for"], moment(reserved["until"])


def parse(data):
    listed = {}
    for raw in data["projects"]:
        project = parse_project(raw)
        if project.id in listed:
            raise ValueError(f"projects.json: id {project.id!r} appears twice.")
        listed[project.id] = project
    for short in listed:
        for long in listed:
            if long.startswith(short + "-"):
                raise ValueError(f"projects.json: id {long!r} starts with id {short!r} and a hyphen, so one repository name "
                                 "could be a claim of either; rename one of them.")
    return Catalog(parse_window(data, "warmup"), parse_window(data, "contest"), listed, parse_limits(data.get("max_repos", [])),
                   parse_max_players(data.get("max_players", 1)))


def parse_max_players(value):
    """projects.json's optional "max_players": a whole number, 1 or more."""
    if type(value) is not int or value < 1:
        raise ValueError(f"projects.json: max_players must be a whole number of players, 1 or more, not {value!r}.")
    return value


def parse_limits(raw):
    """projects.json's optional "max_repos": [{"from": <time>, "limit": <whole number, 1 or more>}, ...], in time order."""
    if not isinstance(raw, list):
        raise ValueError("projects.json: max_repos must be a list of {\"from\": <time>, \"limit\": <number>}.")
    limits = []
    for entry in raw:
        if not (isinstance(entry, dict) and set(entry) == {"from", "limit"} and isinstance(entry["from"], str)
                and type(entry["limit"]) is int and entry["limit"] >= 1):
            raise ValueError(f"projects.json: max_repos entry {entry!r} must be {{\"from\": <time>, \"limit\": <whole number, 1 or more>}}.")
        limits.append((moment(entry["from"]), entry["limit"]))
    if any(later <= earlier for (earlier, _), (later, _) in zip(limits, limits[1:])):
        raise ValueError("projects.json: max_repos entries must be in time order, each later than the one before.")
    return tuple(limits)


def max_repos(text):
    """MAX_REPOS: how many contest projects one player may hold at once; None when unset."""
    text = (text or "").strip()
    if not text:
        return None
    if not re.fullmatch(r"[0-9]+", text) or int(text) < 1:
        raise ValueError(f"MAX_REPOS must be a whole number of projects, 1 or more, like 2, not {text!r}; unset it for no limit.")
    return int(text)


def idle_days(text):
    """IDLE_DAYS: the days a contest claim may go without a push by its player; None when unset."""
    text = (text or "").strip()
    if not text:
        return None
    try:
        days = float(text)
    except ValueError:
        days = math.nan
    if not (math.isfinite(days) and days > 0):
        raise ValueError(f"IDLE_DAYS must be a positive number of days, like 2 or 0.5, not {text!r}; unset it to never release.")
    return days


def load(path=LIST):
    with open(path, encoding="utf-8") as file:
        return parse(json.load(file))


def cell(text):
    return text.replace("|", "\\|").replace("\n", " ")


def reserved_note(project):
    if project.reserved is None:
        return ""
    holder, until = project.reserved
    return f"<br>提名人 @{holder} 优先领, 到 {until.astimezone(BEIJING).strftime('%Y-%m-%d %H:%M')} (北京时间)"


def render(catalog):
    lines = ["# 项目列表", "", "<!-- projects.py 从 projects.json 生成, 不要手改. -->", ""]
    if not catalog.projects:
        return "\n".join(lines + ["项目列表还没公布. 公布之前领取不限项目, 应用名自己起.", ""])
    lines += [
        "在本仓库开「领取仓库」issue, 应用名填下面表里的 id.",
        "",
        "- 热身赛项目谁都能领, 只能在热身赛时间内领.",
        ("- 正式赛项目只能在正式赛时间内领, 同一时间只归一个人: 有人领了, 别人就领不了, 直到他放弃, 或者他领了之后一直没有 push, 项目被收回."
         if catalog.max_players == 1 else
         f"- 正式赛项目只能在正式赛时间内领, 同一时间最多 {catalog.max_players} 个人做: 满了别人就领不了, 直到有人放弃, 或者领了之后一直没有 push, 项目被收回."),
        "- 不想做了, 开「放弃项目」issue: 仓库归档 (只读, 仍然公开), 正式赛项目回到列表.",
        "- 想加项目, 开「提名项目」issue, 维护者审核后加进列表. 加进列表后的一段时间里只有提名人能领, 列表里写着到几点.",
    ]
    for title, warmup, period in (("热身赛项目", True, catalog.warmup), ("正式赛项目", False, catalog.contest)):
        listed = [project for project in catalog.projects.values() if project.warmup == warmup]
        if listed:
            lines += ["", f"## {title}", "", f"领取时间: {period}."]
            if not warmup and catalog.limits:
                steps = ", ".join(f"{start.astimezone(BEIJING).strftime('%Y-%m-%d %H:%M')} 起 {limit} 个" for start, limit in catalog.limits)
                lines += ["", f"每人同时最多领着: {steps} (北京时间)."]
            lines += ["", "| id | 项目 | 档位 | 核心功能 |", "|-|-|-|-|"]
            lines += [f"| `{project.id}` | [{cell(project.name)}]({project.upstream}){reserved_note(project)} | {cell(project.tier)} | "
                      f"{'<br>'.join(map(cell, project.features))} |" for project in listed]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    PAGE.write_text(render(load()), encoding="utf-8")
