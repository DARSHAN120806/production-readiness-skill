from pathlib import Path
import re
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "production-readiness"
LINK = re.compile(r"\]\(([^\s)]+)\)")


def read_markdown(path):
    return path.read_text(encoding="utf-8")


def validate_metadata():
    entrypoint = SKILL / "SKILL.md"
    if not entrypoint.is_file():
        return ["Missing skill entry point"]

    parts = read_markdown(entrypoint).split("---\n", 2)
    if len(parts) != 3 or parts[0] or not parts[2].strip():
        return ["SKILL.md needs YAML frontmatter and a non-empty body"]

    name = re.search(r"^name: (.+)$", parts[1], re.MULTILINE)
    description = re.search(r"^description: (.+)$", parts[1], re.MULTILINE)
    errors = []
    if not name or name[1] != SKILL.name:
        errors.append("Skill name must match its directory")
    if not description or not 0 < len(description[1].strip()) <= 1024:
        errors.append("Skill description must contain 1 to 1024 characters")
    return errors


def headings(path):
    for title in re.findall(r"^#{1,6} +(.+)$", read_markdown(path), re.MULTILINE):
        yield re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")


def validate_links():
    errors = []
    documents = [ROOT / "README.md", *SKILL.rglob("*.md"), *(ROOT / "evals").glob("*.md")]
    for document in documents:
        prose = re.sub(r"^```[^\n]*\n.*?^```[ \t]*$", "", read_markdown(document),
                       flags=re.MULTILINE | re.DOTALL)
        for destination in LINK.findall(prose):
            link = urlsplit(destination)
            if link.scheme or link.netloc:
                continue
            target = (document.parent / unquote(link.path)).resolve() if link.path else document
            boundary = SKILL if document.is_relative_to(SKILL) else ROOT
            if not target.is_relative_to(boundary) or not target.exists():
                errors.append(f"{document.relative_to(ROOT)} has an invalid link: {destination}")
            elif link.fragment and target.suffix == ".md":
                if unquote(link.fragment) not in set(headings(target)):
                    errors.append(f"{document.relative_to(ROOT)} has an invalid anchor: {destination}")
    return errors


def main():
    errors = validate_metadata()
    if not errors:
        errors.extend(validate_links())
    packaged_license = SKILL / "LICENSE"
    if not packaged_license.is_file() or packaged_license.read_bytes() != (ROOT / "LICENSE").read_bytes():
        errors.append("The installed skill must include the repository license")
    if errors:
        raise SystemExit("\n".join(errors))
    print("Skill metadata and local documentation links passed.")


if __name__ == "__main__":
    main()
