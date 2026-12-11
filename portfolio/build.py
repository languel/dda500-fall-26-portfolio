"""Build the DDA500 lecture portfolio from its local materials."""
from dataclasses import dataclass
from html import escape
import json
from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile

SITE = Path(__file__).resolve().parent
ASSIGNMENTS = SITE.parent / "assignments"
ARCHIVE_PREFIX = "dda500-fall-26"
TOKEN = re.compile(r'\[([^\]\n]+)\]\((https?://[^\s)]+)\)|\*\*([^*]+)\*\*|`([^`]+)`')

@dataclass(frozen=True)
class Lecture:
    number: int
    folder: str
    title: str
    source_title: str
    description: str
    note: str
    images: list[dict[str, str]]
    video: dict[str, str] | None = None

    @property
    def slug(self):
        return self.folder

    @property
    def category(self):
        return f"Lecture {self.number}"

    @property
    def cover(self):
        return self.images[0]["file"]


def load_lectures():
    folders = sorted(ASSIGNMENTS.glob("lecture*/lecture.json"), key=lambda p: int(p.parent.name[7:]))
    return [
        Lecture(int(path.parent.name[7:]), path.parent.name, **json.loads(path.read_text(encoding="utf-8")))
        for path in folders
    ]


PROJECTS = load_lectures()


def inline(text):
    result = []
    offset = 0
    for token in TOKEN.finditer(text):
        result.append(escape(text[offset:token.start()]))
        label, href, bold, code = token.groups()
        if href:
            result.append(f'<a href="{escape(href, quote=True)}">{escape(label)}</a>')
        elif bold:
            result.append(f'<strong>{escape(bold)}</strong>')
        else:
            result.append(f'<code>{escape(code)}</code>')
        offset = token.end()
    result.append(escape(text[offset:]))
    return "".join(result)

def markdown(text):
    parts = []
    for block in re.split(r'\n\s*\n', text.strip()):
        lines = block.splitlines()
        if all(line.startswith("- ") for line in lines):
            parts.append("<ul>" + "".join(f"<li>{inline(line[2:])}</li>" for line in lines) + "</ul>")
        elif len(lines) == 1 and re.match(r"^#{1,3} ", lines[0]):
            label = re.sub(r"^#{1,3} ", "", lines[0])
            parts.append(f"<h3>{inline(label)}</h3>")
        else:
            parts.append(f"<p>{inline(' '.join(lines))}</p>")
    return "\n".join(parts)

def shell(title, content, project=None):
    if project:
        masthead_class = "masthead masthead--project"
        nav = '<a class="home" href="index.html" aria-label="Portfolio home" title="Portfolio home">▦</a>\n' + thumbnails(project)
    else:
        masthead_class = "masthead"
        nav = '<div class="intro"><h1>Creative Practice with AI</h1><span aria-hidden="true">•</span><p>DDA500 Fall 2026 · Lecture portfolio</p></div>'
    copy_script = '<script src="copy.js" defer></script>' if project else ""
    return f"""<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title>
<script src="theme.js"></script>
{copy_script}
<link rel="stylesheet" href="styles.css">
<header class="{masthead_class}">
{nav}
<div class="tools"><button type="button" id="about" title="About this portfolio" aria-label="About this portfolio" aria-haspopup="dialog" aria-controls="guide">ⓘ</button><button type="button" id="theme" aria-label="Switch to dark mode" title="Switch to dark mode">☾</button></div>
</header>
<main>{content}</main>
<dialog id="guide" aria-labelledby="guide-title">
<header class="guide-header">
<h2 id="guide-title">About this portfolio</h2>
<form method="dialog"><button autofocus aria-label="Close" title="Close">×</button></form>
</header>
<div class="guide-body">
<p>this is just a demo, not a real portfolio</p>
</div>
</dialog>
</html>
"""

def media(project, name):
    return f"../{ASSIGNMENTS.name}/{project.folder}/{name}"

def thumbnails(current):
    links = []
    for project in PROJECTS:
        label = escape(project.category, quote=True)
        selected = ' aria-current="page"' if project.slug == current.slug else ""
        cover = f'<img src="{media(project, project.cover)}" alt="">'
        links.append(f'<a class="project-thumb" href="{project.slug}.html" aria-label="{label}" title="{label}"{selected}>{cover}</a>')
    return '<nav class="project-nav" aria-label="Lectures">' + "".join(links) + "</nav>"

def package(name, projects):
    archive = SITE / "deliverables" / f"{ARCHIVE_PREFIX}-{name}.zip"
    archive.parent.mkdir(exist_ok=True)
    with ZipFile(archive, "w", compression=ZIP_DEFLATED, compresslevel=5) as bundle:
        for project in projects:
            folder = ASSIGNMENTS / project.folder
            for source in sorted(folder.rglob("*")):
                relative = source.relative_to(folder)
                if source.is_file() and not any(part.startswith(".") or part == "__pycache__" for part in relative.parts):
                    bundle.write(source, source.relative_to(ASSIGNMENTS))
    return archive.relative_to(SITE).as_posix()

def copy_heading(title, source):
    return f"""<div class="copy-heading">
<h2>{title}</h2>
<button class="copy-button" type="button" aria-label="Copy {title.lower()} as Markdown" title="Copy {title.lower()} as Markdown" hidden>⧉</button>
<textarea class="copy-source" readonly hidden>{escape(source)}</textarea>
<span class="copy-status" role="status"></span>
</div>"""

def art(project):
    figures = []
    if project.video:
        video = project.video
        src = media(project, video["file"])
        poster = media(project, video["poster"])
        label = escape(video["caption"], quote=True)
        figures.append(f'<figure class="art"><video controls playsinline preload="none" poster="{poster}" aria-label="{label}"><source src="{src}" type="video/mp4"></video><figcaption>{label}</figcaption></figure>')
    for sample in project.images:
        src = media(project, sample["file"])
        alt = escape(sample["alt"], quote=True)
        caption = escape(sample["caption"])
        figures.append(f'<figure class="art"><img src="{src}" alt="{alt}"><figcaption>{caption}</figcaption></figure>')
    return '<div class="lecture-images">' + "\n".join(figures) + "</div>"


def card(project):
    return f"""<a class="card" href="{project.slug}.html">
<img src="{media(project, project.cover)}" alt="" loading="lazy">
<div class="card-body"><p class="kicker">{project.category}</p><h2>{escape(project.title)}</h2></div>
</a>"""


def detail(project, archive):
    references = (ASSIGNMENTS / project.folder / "references.md").read_text(encoding="utf-8")
    _, _, body = references.partition("## References\n\n")
    links, _, _ = body.partition("\n\n## Image credits")
    note = f"## Lecture note\n\n{project.note}"
    return f"""
<section class="hero">
<p class="kicker">{project.category} · {escape(project.source_title)}</p>
<h1>{escape(project.title)}</h1>
<p class="summary">{escape(project.description)}</p>
</section>
<div class="detail">
{art(project)}
<div class="lecture-sidebar">
<section class="brief">{copy_heading("Lecture note", note)}<p>{escape(project.note)}</p></section>
<section class="process">{copy_heading("References", references)}{markdown(links)}</section>
<section class="downloads" aria-labelledby="downloads-title">
<h2 id="downloads-title">Downloads</h2>
<ul><li><a class="download" href="{archive}" download>Lecture materials ZIP</a></li>
<li><a class="download" href="{media(project, 'references.md')}" download>References and image credits</a></li></ul>
</section>
</div>
</div>
"""


def build():
    archive = package("lecture-materials", PROJECTS)
    cards = "\n".join(card(project) for project in PROJECTS)
    landing = f"""
<section id="works" class="grid" aria-label="Seven lectures">{cards}</section>
<footer class="gallery-footer"><a class="download" href="{archive}" download>Download all lecture materials</a></footer>
"""
    (SITE / "index.html").write_text(shell("Creative Practice with AI · DDA500 Fall 2026", landing), encoding="utf-8")
    for project in PROJECTS:
        archive = package(project.slug, [project])
        page = shell(f"{project.title} · DDA500 Fall 2026", detail(project, archive), project)
        (SITE / f"{project.slug}.html").write_text(page, encoding="utf-8")


if __name__ == "__main__":
    build()
