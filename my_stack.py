"""Read and summarize a small CSV catalog of development tools."""

import csv
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Union


@dataclass(frozen=True)
class Tool:
    name: str
    category: str


def load_stack(path: Union[str, Path]) -> list[Tool]:
    """Load name/category rows, rejecting blank fields and duplicate names."""
    tools = []
    seen = set()
    with Path(path).open(encoding="utf-8", newline="") as source:
        reader = csv.DictReader(source)
        if not {"name", "category"}.issubset(reader.fieldnames or []):
            raise ValueError("CSV requires name and category columns")
        for row in reader:
            name = (row.get("name") or "").strip()
            category = (row.get("category") or "").strip()
            if not name or not category:
                raise ValueError(f"Line {reader.line_num}: blank name or category")
            key = name.casefold()
            if key in seen:
                raise ValueError(f"Line {reader.line_num}: duplicate tool {name!r}")
            seen.add(key)
            tools.append(Tool(name, category))
    return tools


def category_counts(tools: Iterable[Tool]) -> dict[str, int]:
    """Return alphabetically sorted category totals, preserving label case."""
    return dict(sorted(Counter(tool.category for tool in tools).items()))
