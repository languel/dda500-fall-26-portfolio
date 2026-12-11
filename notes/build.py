"""Render the DDA500 notes using the Markdown helpers from the portfolio."""
from dataclasses import dataclass
from html import escape
from pathlib import Path
import re

SITE = Path(__file__).resolve().parent

PAGES = (
    ("intro", "Lecture 1 · W01"),
    ("problem-solving", "Lecture 2 · W02"),
    ("agents", "Lecture 3 · W03"),
    ("art", "Lecture 4 · W04"),
    ("diffusion", "Lecture 5 · W04"),
    ("video", "Lecture 6 · W06"),
    ("worlds", "Lecture 7 · W07"),
    ("studio", "Course guide"),
    ("final-project", "Course guide"),
    ("happenings", "Course guide"),
)


@dataclass(frozen=True)
class Page:
    slug: str
    label: str
    title: str
    summary: str
    sections: list[tuple[str, str]]

    @property
    def href(self):
        return f"{self.slug}.html"


def load_pages():
    pages = []
    for slug, label in PAGES:
        source = (SITE / "content" / f"{slug}.md").read_text(encoding="utf-8")
        front, *parts = re.split(r"^## ", source.strip(), flags=re.M)
        heading, summary = front.split("\n\n", 1)
        sections = [tuple(part.strip().split("\n\n", 1)) for part in parts]
        pages.append(Page(slug, label, heading.removeprefix("# "), summary.strip(), sections))
    return pages


def anchor(title):
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


def page_links(pages, current=None):
    entries = []
    for page in pages:
        selected = ' aria-current="page"' if current == page else ""
        entries.append(f'<li><a href="{page.href}"{selected}>{escape(page.title)}</a></li>')
    return "<ul>" + "".join(entries) + "</ul>"


def render_shell(title, subject, pages, current=None):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)} · DDA500 Fall 2026</title>
<script src="../portfolio/theme.js"></script>
<link rel="stylesheet" href="../portfolio/styles.css">
<link rel="stylesheet" href="styles.css">
</head>
<body>
<a class="skip" href="#notes-main">Skip to content</a>
<header class="masthead notes-masthead">
  <a class="course-home" href="index.html">Creative Practice with AI</a>
  <div class="tools"><a class="demo-link" href="../portfolio/index.html">Portfolio demo</a>
  <button type="button" id="theme" aria-label="Switch to dark mode" title="Switch to dark mode">☾</button></div>
</header>
<main class="notes-layout" id="notes-main">
  <nav class="course-nav" aria-label="Course navigation">
    <details class="course-menu" open>
      <summary>Course contents</summary>
      <div class="course-links">
        <h2>Lectures</h2>{page_links(pages[:7], current)}
        <h2>Course guides</h2>{page_links(pages[7:], current)}
      </div>
    </details>
  </nav>
{subject.strip()}
</main>
<script src="notes.js" defer></script>
</body>
</html>
"""


def landing(pages, inline):
    def entries(items):
        return "<ul class=\"notes-index\">" + "\n".join(
            f'<li><p class="kicker">{escape(page.label)}</p><h3><a href="{page.href}">{escape(page.title)}</a></h3><p>{inline(page.summary)}</p></li>'
            for page in items
        ) + "</ul>"
    return f"""
<article class="notes-document">
  <header class="notes-hero">
    <p class="kicker">DDA500 · Fall 2026</p>
    <h1>Lecture notes</h1>
    <p class="notes-intro">Creative Practice with AI moves from evaluating models to making images, video, and interactive worlds. These notes bring together the semester’s lectures, studio exercises, reading lists, and final-project guidance.</p>
  </header>
  <section class="notes-section"><h2>Lectures</h2>{entries(pages[:7])}</section>
  <section class="notes-section"><h2>Course guides</h2>{entries(pages[7:])}</section>
</article>
"""


def lesson(page, pages, inline, markdown):
    contents = "".join(f'<li><a href="#{anchor(title)}">{escape(title)}</a></li>' for title, _ in page.sections)
    sections = "\n".join(
        f'<section class="notes-section" aria-labelledby="{anchor(title)}"><h2 id="{anchor(title)}">{escape(title)}</h2>{markdown(body)}</section>'
        for title, body in page.sections
    )
    example = ""
    if page.slug == "worlds":
        example = """
<figure class="art notes-demo">
  <video controls playsinline preload="none" poster="../assignments/lecture7/auric-poster.webp" aria-label="Auric — The Ember Road playthrough">
    <source src="../assignments/lecture7/auric-playthrough.mp4" type="video/mp4">
  </video>
  <figcaption>Auric — The Ember Road · Class demo by Liubo Borissov</figcaption>
</figure>"""
    index = pages.index(page)
    links = []
    for offset, label in ((-1, "Previous"), (1, "Next")):
        position = index + offset
        if 0 <= position < len(pages):
            neighbor = pages[position]
            links.append(f'<a href="{neighbor.href}"><span>{label}</span>{escape(neighbor.title)}</a>')
    nav = '<nav class="page-links" aria-label="Adjacent notes">' + "".join(links) + "</nav>"
    return f"""
<article class="notes-document">
  <header class="notes-hero">
    <p class="kicker">{escape(page.label)}</p>
    <h1>{escape(page.title)}</h1>
    <p class="notes-intro">{inline(page.summary)}</p>
  </header>
  <nav class="page-contents" aria-label="On this page"><h2>On this page</h2><ul>{contents}</ul></nav>
{example.strip()}
  {sections}
  {nav}
</article>
"""


def build(inline, markdown):
    pages = load_pages()
    (SITE / "index.html").write_text(render_shell("Lecture notes", landing(pages, inline), pages), encoding="utf-8")
    for page in pages:
        content = lesson(page, pages, inline, markdown)
        (SITE / page.href).write_text(render_shell(page.title, content, pages, page), encoding="utf-8")


if __name__ == "__main__":
    from portfolio.build import inline, markdown

    build(inline, markdown)
