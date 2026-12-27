"""Check NeuralForge Atlas resource consistency without network calls."""
import csv
import re
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parent
with (root / "resources.csv").open(encoding="utf-8", newline="") as stream:
    rows = list(csv.DictReader(stream))
readme = (root / "README.md").read_text(encoding="utf-8")
pattern = re.compile(r"^(\d+)\. \[([^\]]+)\]\((https://github\.com/[^)\s]+)\) — \*\*(Beginner|Intermediate|Advanced)\*\*\. (.+)$", re.M)
items = pattern.findall(readme)
assert rows, "CSV is empty"
assert len(items) == len(rows), "README and CSV counts differ"
assert len({r["repository_id"] for r in rows}) == len(rows), "Duplicate repository IDs"
assert all(r["repository_id"].isdigit() for r in rows), "Invalid repository ID"
assert len({r["url"].casefold() for r in rows}) == len(rows), "Duplicate canonical URL"
assert len(re.findall(r"\]\((https://github\.com/[^)\s]+)\)", readme)) == len(rows), "Extra GitHub repository links"
for i, (row, item) in enumerate(zip(rows, items), start=1):
    num, repo, url, level, description = item
    assert int(num) == int(row["number"]) == i, f"Number mismatch at {i}"
    assert repo == row["repository"] and url == row["url"] == "https://github.com/" + repo, f"Repository/link mismatch at {i}"
    assert re.fullmatch(r"[^/]+/[^/]+", repo), f"Not a repository link at {i}"
    assert level == row["level"], f"Level mismatch at {i}"
    assert description == row["description"], f"Description mismatch at {i}"
    assert row["visibility"] == "public" and row["archived"].lower() == "false", f"Unexpected status at {i}"
    assert row["verified_utc_date"] and row["verification_method"], f"Missing verification at {i}"
category = None
observed = Counter()
actual_categories=[]
for line in readme.splitlines():
    if line.startswith("## "):
        category = line[3:]
    if pattern.fullmatch(line):
        observed[category] += 1
        actual_categories.append(category)
assert actual_categories == [r["category"] for r in rows], "Category order or placement mismatch"
assert observed == Counter(r["category"] for r in rows), "Category counts differ"
print(f"Validated {len(rows)} unique resources in {len(observed)} categories.")
