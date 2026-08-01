from __future__ import annotations

from pathlib import Path

import yaml

DELIMITER = "---"


def parse_frontmatter(path: Path) -> tuple[dict, str]:
    """Split a vault markdown file into its YAML frontmatter dict and body text."""
    text = path.read_text()
    _, _, rest = text.partition(DELIMITER)
    raw_frontmatter, _, body = rest.partition(DELIMITER)
    frontmatter = yaml.safe_load(raw_frontmatter) or {}
    return frontmatter, body.strip()
