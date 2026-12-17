"""Small, offline helpers for a Markdown notebook. Run from the repository root."""

import argparse
import posixpath
import re
import subprocess
import sys
from datetime import date
from pathlib import Path
from urllib.parse import unquote

DESTINATIONS = {
    "area": "areas",
    "project": "projects",
    "meeting": "projects",
    "decision": "decisions",
    "note": "resources",
    "source": "resources",
    "guide": "resources",
}
WORKING = set(DESTINATIONS.values())
LINK = re.compile(r"\[(?:\\.|[^\]\\])*\]\(<?([^\s)>]+)>?(?:\s+\"[^\"]*\")?\)")
REVIEW = "**Review by**"


def new(kind, title, today):
    title = " ".join(title.split())
    slug = re.sub(r"[^\w]+", "-", title.lower()).strip("-")
    if not slug or len(slug.encode()) > 200:
        raise ValueError("Use a short title containing a letter or number.")
    folder = Path(DESTINATIONS[kind])
    note = folder / f"{today}-{slug}.md"
    index = folder / "README.md"
    if not index.is_file() or index.is_symlink() or folder.is_symlink():
        raise ValueError(f"Expected a local index at {index}")
    template = Path("templates", f"{kind}.md").read_text(encoding="utf-8")
    # Keep a typed title from introducing new links or HTML in the index.
    label = re.sub(r"([\\\[\]<>*_\x60#~|])", r"\\\1", title)
    with note.open("x", encoding="utf-8") as out:
        out.write(f"# {label}\n" + template.partition("\n")[2])
    try:
        with index.open("a", encoding="utf-8") as out:
            out.write(f"\n- [{label}]({note.name})\n")
    except OSError:
        note.unlink()
        raise
    print(f"Created {note} and linked it from {index}")


def prose(body):
    """Yield numbered lines outside fenced and inline code."""
    fence = None
    for number, line in enumerate(body.splitlines(), 1):
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if fence:
            if line.strip().startswith(fence) and not line.strip().strip(fence[0]):
                fence = None
        elif line.lstrip().startswith("<!--") and line.rstrip().endswith("-->"):
            continue
        elif marker:
            fence = marker[1]
        else:
            yield (
                number,
                re.sub(r"(`+)(.+?)\1", r"\2", line)
                if line.startswith("#")
                else re.sub(r"(`+).+?\1", "", line),
            )


def headings(lines):
    result = set()
    for _, line in lines:
        match = re.match(r"^ {0,3}#{1,6}\s+(.+)", line)
        if match:
            base = re.sub(r"[^\w -]", "", match[1].strip().lower()).replace(" ", "-")
            slug, n = base, 0
            while slug in result:
                n += 1
                slug = f"{base}-{n}"
            result.add(slug)
    return result


def inspect_notes(files, today):
    pages = {
        path: list(prose(Path(path).read_text(encoding="utf-8")))
        for path in sorted(files)
        if path.endswith(".md")
    }
    anchors = {name: headings(lines) for name, lines in pages.items()}
    links = {name: set() for name in pages}
    errors, queue = [], []
    for name, lines in pages.items():
        for number, line in lines:
            location = f"{name}:{number}"
            if name in ("INBOX.md", "QUESTIONS.md") and re.match(
                r"^\s*[-*] \[ \] ", line
            ):
                queue.append(f"{location} {line.strip()}")
            if line.startswith(REVIEW):
                value = line[len(REVIEW) :].strip()
                try:
                    due = date.fromisoformat(value)
                    if due.isoformat() != value:
                        raise ValueError
                except ValueError:
                    errors.append(f"{location} expected a review date in YYYY-MM-DD")
                else:
                    if due <= today:
                        queue.append(f"Review due {due} · {location}")
            for href in LINK.findall(line):
                if re.match(r"^(?:[a-zA-Z][\w+.-]*:|//)", href):
                    continue
                target, _, fragment = href.partition("#")
                path = unquote(target.split("?")[0])
                dest = name
                if path:
                    base = "" if path.startswith("/") else posixpath.dirname(name)
                    dest = posixpath.normpath(posixpath.join(base, path.lstrip("/")))
                    if dest not in files and f"{dest}/README.md" in pages:
                        dest += "/README.md"
                if dest not in files:
                    errors.append(f"{location} missing file {href}")
                elif dest in pages:
                    links[name].add(dest)
                    if fragment and unquote(fragment) not in anchors[dest]:
                        errors.append(f"{location} missing heading {href}")

    seen, pending = set(), ["HOME.md"]
    while pending:
        page = pending.pop()
        if page not in seen:
            seen.add(page)
            pending.extend(links.get(page, ()))
    for name in sorted(pages.keys() - seen):
        if name.split("/")[0] in WORKING:
            queue.append(f"Unlinked from Home · {name}")
    return errors, queue, len(pages)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(required=True, dest="command")
    create = commands.add_parser("new", help="create and index a note")
    create.add_argument("kind", choices=sorted(DESTINATIONS))
    create.add_argument("title")
    commands.add_parser("review", help="show the review queue")
    commands.add_parser("check", help="validate local links and review dates")
    args = parser.parse_args()
    if not Path("HOME.md").is_file():
        parser.error("Run this from the notebook root containing HOME.md.")
    if args.command == "new":
        new(args.kind, args.title, date.today())
        return 0
    output = subprocess.check_output(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"]
    )
    files = {
        key
        for key in output.decode().split("\0")
        if key and Path(key).is_file() and not Path(key).is_symlink()
    }
    errors, queue, count = inspect_notes(files, date.today())
    if args.command == "review":
        print("\n".join(queue) or "Review queue is clear.")
        print("See REVIEW.md for the weekly routine.")
    for error in errors:
        print(error, file=sys.stderr)
    print(f"Checked {count} Markdown files · {len(errors)} errors")
    return int(bool(errors))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        sys.exit(str(exc))
