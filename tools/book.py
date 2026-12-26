"""Check the book, refresh GitHub navigation or build offline editions."""
import argparse
import posixpath
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAV = "<!-- navigation -->"
LINK = re.compile(r'(?<=\]\()([^)]+)(?=\))|(?<=src=")([^"]+)(?=")')


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def contents():
    entries = []
    for line in read("SUMMARY.md").splitlines():
        if not line.strip() or line.startswith("# "):
            continue
        match = re.fullmatch(r"\s*\* \[(.+)\]\(([^)]+\.md)\)", line)
        if not match:
            raise ValueError(f"Invalid line in SUMMARY.md: {line}")
        title, page = match.groups()
        if not (ROOT / page).resolve().is_relative_to(ROOT):
            raise ValueError(f"Page outside book directory: {page}")
        entries.append((title, page))
    paths = [path for _, path in entries]
    if not paths or len(paths) != len(set(paths)):
        raise ValueError("Empty or duplicate entries in SUMMARY.md")
    if len({anchor(p) for p in paths}) != len(paths):
        raise ValueError("Two pages have the same offline anchor")
    return entries


def navigation(entries, index):
    _, page = entries[index]
    folder = posixpath.dirname(page)

    def link(title, target):
        return f"[{title}]({posixpath.relpath(target, folder or '.')})"

    lines = [NAV, ""]
    if page.endswith("/README.md"):
        children = [(t, p) for t, p in entries if p != page and posixpath.dirname(p) == folder]
        body = read(page).partition(NAV)[0]
        if not all(f"]({posixpath.basename(p)})" in body for _, p in children):
            lines.extend(f"{i}. {link(t, p)}" for i, (t, p) in enumerate(children, 1))
            lines.append("")
    prev = entries[index - 1][1] if index else "README.md"
    following = entries[index + 1][1] if index + 1 < len(entries) else "README.md"
    links = [link("← Previous" if index else "← Home", prev), link("Contents", "SUMMARY.md"),
             link("Next →" if following != "README.md" else "Home →", following)]
    return "\n".join(lines + ["---", "", " · ".join(links), ""])


def resolve(page, target):
    return posixpath.normpath(posixpath.join(posixpath.dirname(page), target))


def check(entries, write):
    # Use case-sensitive paths even on Windows and macOS.
    folders = {"", "assets", "tools"} | {posixpath.dirname(p) for _, p in entries}
    files = {p.relative_to(ROOT).as_posix()
             for folder in folders if (ROOT / folder).is_dir()
             for p in (ROOT / folder).iterdir() if p.is_file()}
    pages = {p for _, p in entries} | {"README.md", "SUMMARY.md", "CONTRIBUTING.md"}
    errors = []
    for page in sorted(pages - files):
        errors.append(f"Missing page: {page}")
    if errors:
        raise ValueError("\n".join(errors))
    for i, (_, page) in enumerate(entries):
        source = read(page)
        if not source.startswith("#"):
            errors.append(f"{page}: start with a Markdown heading")
        updated = source.partition(NAV)[0].rstrip() + "\n\n" + navigation(entries, i)
        if updated != source:
            if write:
                (ROOT / page).write_text(updated, encoding="utf-8")
            else:
                errors.append(f"{page}: refresh navigation with --write")
    for page in sorted(pages):
        for match in LINK.finditer(read(page)):
            target = match.group()
            if target.startswith(("https://", "http://", "#")):
                continue
            dest = resolve(page, target.partition("#")[0])
            if dest not in files:
                errors.append(f"{page}: broken link to {target}")
    if errors:
        raise ValueError("\n".join(errors))
    print(f"Checked {len(entries)} book pages and their local links.")


def anchor(page):
    return re.sub("[^a-z0-9]+", "-", page[:-3].lower()).strip("-")


def build(entries):
    chapters = []
    for _, page in entries:
        body = read(page).split(NAV)[0].strip()
        body = re.sub(r"^#.*", lambda m: m.group() + " {#" + anchor(page) + "}", body)

        def local_link(match):
            target = match.group()
            if "://" in target:
                return target
            path = resolve(page, target)
            return "#" + anchor(path) if path.endswith(".md") else path

        chapters.append(LINK.sub(local_link, body))
    book = "\n\n".join(chapters).encode()
    output = ROOT / "_book"
    output.mkdir(exist_ok=True)
    formats = {
        "html": ["--section-divs", "--embed-resources",
                 "--css=tools/reader.css", "--include-after-body=tools/reader.html"],
        "epub": ["--epub-title-page=false", "--css=tools/ebook.css"],
    }
    for ext, options in formats.items():
        destination = output / f"ProgrammingBlockchain.{ext}"
        subprocess.run(["pandoc", "--standalone", "--from=markdown-implicit_figures-smart",
                        "--metadata=lang:en", "--metadata=title:Programming the Blockchain in C#",
                        "--metadata=author:Nicolas Dorier, Bill Strait and nopara73",
                        "--toc", "--toc-depth=2", "--metadata=toc-title:Contents",
                        "--fail-if-warnings", *options, "-o", str(destination)],
                       input=book, cwd=ROOT, check=True)
        print(destination)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="refresh chapter links from SUMMARY.md")
    parser.add_argument("--build", action="store_true", help="create HTML and EPUB with Pandoc")
    args = parser.parse_args()
    try:
        entries = contents()
        check(entries, args.write)
        if args.build:
            build(entries)
    except (ValueError, OSError) as error:
        parser.error(str(error))
