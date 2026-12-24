#!/usr/bin/env python3
"""Look things up in Raghav's Recipe: search TEXT | site NN | recipes | recipe N | effects | effect NN.N"""
import json
import re
import sys
from pathlib import Path

REF = Path(__file__).resolve().parent.parent / "references"


def notes():
    return sorted((REF / "sites").glob("*.md"))


def effect_files():
    return sorted((REF / "effects").glob("*.md"))


def search(text):
    words = text.lower().split()
    hits = 0
    for path in [REF / "playbook.md", REF / "real-subjects.md", *notes(), *effect_files()]:
        lines = path.read_text(encoding="utf-8").splitlines()
        found = [(n, l.strip()) for n, l in enumerate(lines, 1) if all(w in l.lower() for w in words)]
        if found:
            hits += len(found)
            print(f"\n{path.relative_to(REF.parent)}")
            for n, line in found[:4]:
                print(f"  {n}: {line[:220]}")
            if len(found) > 4:
                print(f"  ... {len(found) - 4} more")
    if not hits:
        sys.exit(f"Nothing found for: {text}")


def site(number):
    nn = number.zfill(2)
    data = json.loads((REF / "library.json").read_text(encoding="utf-8"))
    found = next((s for s in data["sites"] if s["nn"] == nn), None)
    if not found:
        sys.exit(f"Sites run from 01 to {len(data['sites'])}.")
    for key, value in found.items():
        if value not in (None, [], ""):
            print(f"{key}: {json.dumps(value, ensure_ascii=False)}")
    print("note: " + str(next(p for p in notes() if p.name.startswith(nn)).relative_to(REF.parent)))
    for path in effect_files():
        if path.name.startswith(nn):
            print("rebuilt effects: " + str(path.relative_to(REF.parent)))


def sections():
    html = (REF / "recipes.html").read_text(encoding="utf-8")
    return re.findall(r'<section class="recipe".*?</section>', html, re.S)


def title(section):
    return re.sub(r"<[^>]+>", "", re.search(r"<h2>(.*?)</h2>", section, re.S).group(1))


def recipe(number):
    items = sections()
    if not number.isdigit() or not 1 <= int(number) <= len(items):
        sys.exit(f"Recipes run from 1 to {len(items)}.")
    print(items[int(number) - 1])


def effects():
    for path in effect_files():
        text = path.read_text(encoding="utf-8")
        print("\n" + re.match(r"# (.+?): ", text).group(1))
        for number, name in re.findall(r"^## (\d+)\. (.+)$", text, re.M):
            print(f"  {path.name[:2]}.{number}  {name}")


def effect(key):
    parts = re.fullmatch(r"(\d\d)\.(\d+)", key)
    path = next((p for p in effect_files() if parts and p.name.startswith(parts.group(1))), None)
    found = re.split(r"^## (?=\d+\. )", path.read_text(encoding="utf-8"), flags=re.M)[1:] if path else []
    if not parts or not 1 <= int(parts.group(2)) <= len(found):
        sys.exit("No such effect. The command `effects` lists them, for example 44.2.")
    print("## " + found[int(parts.group(2)) - 1].rstrip())


def main():
    args = sys.argv[1:]
    if args == ["recipes"]:
        print("\n".join(title(s) for s in sections()))
    elif args == ["effects"]:
        effects()
    elif len(args) >= 2 and args[0] == "search":
        search(" ".join(args[1:]))
    elif len(args) == 2 and args[0] in ("site", "recipe", "effect"):
        {"site": site, "recipe": recipe, "effect": effect}[args[0]](args[1])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
