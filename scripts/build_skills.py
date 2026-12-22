#!/usr/bin/env python3
"""Build agent skills (plugin/skills/*/SKILL.md) from the field-tested workflow cards.

The cards are the source of truth. Run this after editing a field-tested card;
scripts/lint_repo.py fails when the skills are out of date.
"""

from __future__ import annotations

import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "plugin" / "skills"
BLOB = "https://github.com/Richicinschi/awesome-agent-workflows/blob/main"
SHIPPED = ("field-tested",)
# Card sections an agent needs at run time, in card order.
KEEP = ("Goal", "Agent brief", "Steps", "Verification checklist", "Failure modes", "Human gate")
LOCAL_LINK = re.compile(r"\]\((?!https?://|mailto:|#)([^)]+)\)")
# "see [Card](NN-id.md)" or "use [Card](NN-id.md)" sends the agent to another card for instructions.
CARD_POINTER = re.compile(r"\b(see|use) \[[^\]]+\]\(\d+-([a-z0-9-]+)\.md\)", re.IGNORECASE)
SENTENCE = re.compile(r" [A-Z][^.\n]*\b(?:see|use) \[[^\]]+\]\(\d+-([a-z0-9-]+)\.md\)\.")


def sections(text: str) -> dict[str, str]:
    found: dict[str, list[str]] = {}
    current = None
    fenced = False
    for line in text.split("\n"):
        if line.startswith("```"):
            fenced = not fenced
        if not fenced and line.startswith("## "):
            current = line[3:].strip()
            found[current] = []
        elif current is not None:
            found[current].append(line)
    return {name: "\n".join(lines).strip() for name, lines in found.items()}


def absolute_links(text: str, card: str) -> str:
    base = (Path(card).parent).as_posix()

    def repl(match: re.Match[str]) -> str:
        target = (Path(base) / match.group(1)).as_posix()
        parts: list[str] = []
        for piece in target.split("/"):
            if piece == "..":
                if not parts:
                    raise SystemExit(f"{card}: link climbs above the repo root: {match.group(1)}")
                parts.pop()
            elif piece != ".":
                parts.append(piece)
        return f"]({BLOB}/{'/'.join(parts)})"

    return LOCAL_LINK.sub(repl, text)


def skill_pointers(text: str, shipped: set[str]) -> str:
    """Name the skill in this plugin, so an agent never fetches its instructions from the web.

    A sentence that ends in a pointer to a card outside the plugin is left out.
    """
    text = SENTENCE.sub(lambda m: m.group(0) if m.group(1) in shipped else "", text)

    def repl(match: re.Match[str]) -> str:
        verb, card = match.groups()
        if card not in shipped:
            raise SystemExit(f"a shipped card sends the agent to {card}, which is not in the plugin")
        return f"{verb} the `{card}` skill"

    return CARD_POINTER.sub(repl, text)


def render(item: dict, shipped: set[str]) -> str:
    text = (ROOT / item["path"]).read_text(encoding="utf-8").replace("\r\n", "\n")
    found = sections(text)
    trigger = item["trigger"].rstrip(".")
    first = trigger.split()[0]
    if not (len(first) > 1 and first.isupper()):  # keep acronyms such as "CI" intact
        trigger = trigger[0].lower() + trigger[1:]
    lead = "Use" if trigger.split()[0] in ("before", "after", "during", "while", "when") else "Use when"
    description = f"{lead} {trigger}. {item['goal']}"
    body = [
        "---",
        f"name: {item['id']}",
        f"description: {json.dumps(description, ensure_ascii=False)}",
        "---",
        "",
        f"# {item['title']}",
        "",
        f"Status: {item['status']}. The full card, with the stories behind it, for people: {BLOB}/{item['path']}",
    ]
    for name in KEEP:
        if name in found:
            body += ["", f"## {name}", "", absolute_links(skill_pointers(found[name], shipped), item["path"])]
    return "\n".join(body) + "\n"


def render_all() -> dict[str, str]:
    data = json.loads((ROOT / "agent-workflows.json").read_text(encoding="utf-8"))
    items = [item for item in data if item.get("status") in SHIPPED]
    shipped = {item["id"] for item in items}
    return {item["id"]: render(item, shipped) for item in items}


def main() -> None:
    skills = render_all()
    if SKILLS.exists():
        shutil.rmtree(SKILLS)
    for skill_id, content in skills.items():
        target = SKILLS / skill_id / "SKILL.md"
        target.parent.mkdir(parents=True)
        target.write_text(content, encoding="utf-8", newline="\n")
    print(f"built {len(skills)} skills in {SKILLS.relative_to(ROOT).as_posix()}")


if __name__ == "__main__":
    main()
