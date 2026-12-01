"""Structure and word-count contract for artemis_vi/index.html (Artemis VI roadmap page)."""

from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path

PAGE = Path(__file__).resolve().parents[1] / "artemis_vi" / "index.html"


class _Tree(HTMLParser):
    """Collects body-level sections, headings, paragraphs, table rows and the image prompt."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[str] = []
        self.top_sections: list[dict] = []
        self.body_children: list[str] = []
        self.lede = ""
        self.current: dict | None = None
        self.text_target: list[str] | None = None
        self.in_tbody = False
        self.head = ""

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        depth_main = "main" in self.stack and self.stack[-1] == "main"
        if depth_main:
            self.body_children.append(tag)
            if tag == "section":
                self.current = {"id": attrs.get("id"), "h2": "", "h3": [], "p": [], "rows": 0, "code": ""}
                self.top_sections.append(self.current)
            elif tag == "p":
                self.text_target = []
        elif self.current is not None:
            if tag in ("h2", "h3", "p", "code"):
                self.text_target = []
            if tag == "tbody":
                self.in_tbody = True
            if tag == "tr" and self.in_tbody:
                self.current["rows"] += 1
        if tag == "head":
            self.text_target = None
        self.stack.append(tag)

    def handle_endtag(self, tag):
        if self.stack and self.stack[-1] == tag:
            self.stack.pop()
        if tag == "tbody":
            self.in_tbody = False
        if self.text_target is None:
            return
        text = "".join(self.text_target)
        if self.current is None and tag == "p":
            self.lede = text
            self.text_target = None
        elif self.current is not None and tag in ("h2", "h3", "p", "code"):
            if tag == "h2":
                self.current["h2"] = text
            elif tag == "h3":
                self.current["h3"].append(text)
            elif tag == "p":
                self.current["p"].append(text)
            else:
                self.current["code"] = text
            self.text_target = None
        if tag == "main":
            self.current = None

    def handle_data(self, data):
        if self.text_target is not None:
            self.text_target.append(data)


def _parse() -> tuple[str, _Tree]:
    raw = PAGE.read_text(encoding="utf-8")
    tree = _Tree()
    tree.feed(raw)
    return raw, tree


def _words(text: str) -> int:
    return len(text.split())


def test_document_shell_and_tailwind_cdn():
    raw, _ = _parse()
    assert raw.startswith("<!DOCTYPE html>")
    assert '<script src="https://cdn.tailwindcss.com/3.4.16"></script>' in raw
    assert "<head>" in raw and "<body" in raw


def test_body_is_one_sentence_then_exactly_five_sections_in_order():
    _, tree = _parse()
    assert tree.body_children == ["p", "section", "section", "section", "section", "section"]
    assert tree.lede.count(". ") == 0 and tree.lede.endswith(".")
    assert [s["h2"] for s in tree.top_sections] == [
        "1. Visionary Company Manifesto",
        "2. Technical Spec Sheet",
        "3. Use-Case Scenarios",
        "4. Flagship Product Image Prompt",
        "5. 12-Month Implementation Roadmap (2026-2027)",
    ]


def test_manifesto_is_exactly_300_words():
    _, tree = _parse()
    manifesto = tree.top_sections[0]
    assert len(manifesto["p"]) == 1
    assert _words(manifesto["p"][0]) == 300


def test_spec_sheet_has_exactly_five_rows():
    raw, tree = _parse()
    assert tree.top_sections[1]["rows"] == 5
    assert "<th scope=\"col\">Grounded 2026 Tech</th>" in raw


def test_three_use_cases_each_150_to_200_words():
    _, tree = _parse()
    cases = tree.top_sections[2]
    assert cases["h3"] == ["Enterprise", "Healthcare", "Consumer"]
    assert len(cases["p"]) == 3
    for text in cases["p"]:
        assert 150 <= _words(text) <= 200, _words(text)


def test_image_prompt_is_a_single_line():
    _, tree = _parse()
    prompt = tree.top_sections[3]["code"]
    assert prompt and "\n" not in prompt


def test_roadmap_has_five_phases_and_required_columns():
    raw, tree = _parse()
    assert tree.top_sections[4]["rows"] == 5
    for column in ("Phase", "Timeline", "Milestones", "Deliverables", "Success Metrics"):
        assert f'<th scope="col">{column}</th>' in raw


def test_known_inaccuracies_stay_out():
    raw, _ = _parse()
    lowered = raw.lower()
    # SPD is a suspended-particle device, not electrochromic.
    assert "electrochromic" not in lowered
    # Quantum processors are reached through IBM's cloud service, not embedded in glass or homes.
    assert "quantum edge" not in lowered and "quantum co-processor" not in lowered
    assert "net-negative" not in lowered
