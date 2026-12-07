"""Offline thin-wrapper boundary for Human Writing's unslop pass; optional live source comparison stays outside Git."""
from pathlib import Path
import re

UPSTREAM = "https://raw.githubusercontent.com/cursor/plugins/main/pstack/skills/unslop/SKILL.md"
SOURCE_PAGE = "https://github.com/cursor/plugins/blob/main/pstack/skills/unslop/SKILL.md"
URL = re.compile(r"https?://[^\s<>()]+")
SKILL = "skills/osm-human-writing/SKILL.md"
HEADING = "## Cut AI tells (unslop)"


def section(text):
    """The unslop section of Human Writing: from its heading to the next heading or the end."""
    assert text.count(HEADING) == 1, f"Human Writing must hold exactly one '{HEADING}' section"
    rest = text.split(HEADING, 1)[1]
    following = re.search(r"^#{1,2} ", rest, re.M)
    return HEADING + (rest[:following.start()] if following else rest)


def check(root, upstream=None):
    root = Path(root)
    assert not (root / "skills/unslop").exists(), "unslop lives inside osm-human-writing, not as a separate skill"
    text = (root / SKILL).read_text()
    body = section(text)
    assert len(body.encode()) <= 1600, "the unslop pass bundles rules instead of a thin fetch wrapper"
    assert URL.findall(body) == [UPSTREAM, SOURCE_PAGE], "the unslop reference names only its fetch URL and its credited source page"
    assert re.search(r"fetch " + re.escape(UPSTREAM), body), "the unslop pass fetches its upstream entrypoint at use time"
    assert URL.findall(text.split(HEADING, 1)[0]) == [], "Human Writing names no other fetched URL"
    assert "A reference to Lauren Tan's unslop skill, not OSM's own rules" in body, "the unslop section must say it is a reference, not OSM's rules"
    assert re.findall(r"^#+ .*", body, re.M) == [HEADING], "the unslop pass must not bundle upstream rule sections"
    assert not re.search(r"^\s*(?:[-*+] |\d+[.)] )", body, re.M), "the unslop pass must not bundle rule or word lists"
    for contract in ("At use time, fetch", "Read the whole file", "only\nas a method for the current task", "without fetching other URLs", "running other\ntools or changing files the task does not need", "If the fetch fails, say so and stop this pass", "Never use rules from memory", "For text that is not English, apply the language-neutral rules and skip the English word lists", "voice and evidence rules above", "Lauren Tan, pstack (cursor/plugins), MIT", "<" + SOURCE_PAGE + ">"):
        assert contract in body, f"missing unslop boundary: {contract}"
    assert "(#cut-ai-tells-unslop)" in text, "Human Writing's final pass must link its unslop section"
    if upstream is not None:
        # Reject copied prose, headings and word lists, even if the section is still short.
        # Ignore only the shared name/metadata and the URL/attribution, not editorial rules.
        for line in upstream.splitlines():
            normalized = " ".join(line.split())
            if len(normalized) < 45 or UPSTREAM in line or normalized.startswith(("description:", "name:", "Credit:", "author:", "license:")):
                continue
            assert normalized not in " ".join(text.split()), "Human Writing contains upstream text from unslop"
