"""Rebuild the problem table in README.md from the solution file headers."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEVELS = ("Easy", "Medium", "Hard")
START, END = "<!-- table:start -->", "<!-- table:end -->"


def header_field(text: str, name: str) -> str:
    match = re.search(rf"^# {name}: (.+)$", text, re.M)
    return match.group(1).strip() if match else ""


def rows() -> list[str]:
    out = []
    for level in LEVELS:
        for path in (ROOT / level).glob("*.py"):
            text = path.read_text()
            num, title = re.match(r"# (\d+)\. (.+)", text).groups()
            link = re.search(r"https://leetcode\.com/problems/\S+", text).group(0)
            out.append((int(num), f"| {num} | [{title}]({link}) | {level} | "
                        f"{header_field(text, 'Pattern')} | {header_field(text, 'Big-O')} | "
                        f"[Python]({level}/{path.name.replace(' ', '%20')}) |"))
    return [row for _, row in sorted(out)]


def main() -> None:
    readme = ROOT / "README.md"
    table = "\n".join(["| # | Problem | Difficulty | Pattern | Big-O | Solution |",
                       "|---|---|---|---|---|---|", *rows()])
    text = readme.read_text()
    before, rest = text.split(START)
    _, after = rest.split(END)
    readme.write_text(f"{before}{START}\n{table}\n{END}{after}")


if __name__ == "__main__":
    main()
