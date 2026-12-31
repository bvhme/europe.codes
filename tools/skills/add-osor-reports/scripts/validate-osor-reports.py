#!/usr/bin/env python3
"""Validate OSOR source separation and README-based country/organization indexes."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[4]
OSPO_HEADING = "## Has an OSPO, and what does it do"
INDEX_SECTIONS = (
    "## Develops software",
    "## Open source policy and stance",
    "## Where it develops its software",
    OSPO_HEADING,
)
REPORT_SECTIONS = (
    "## Open source policy and legal framework",
    "## Public-sector actors and software development",
    "## Open source initiatives",
    "## Source context",
)
SOURCE_FIELDS = ("document-source-url", "document-source-title")
INTERNATIONAL_KINDS = {"international", "international-organization"}


def parse_frontmatter(text: str, relative: Path, errors: list[str]) -> dict[str, str]:
    if not text.startswith("---\n") or "\n---\n" not in text[4:]:
        errors.append(f"{relative}: missing YAML frontmatter")
        return {}
    frontmatter = text.split("---", 2)[1]
    fields = {}
    for line in frontmatter.splitlines():
        if not line.strip() or line.startswith((" ", "\t")):
            continue
        key, separator, value = line.partition(":")
        if separator:
            fields[key.strip()] = value.strip()
    return fields


def section_body(text: str, heading: str) -> str | None:
    match = re.search(
        rf"^{re.escape(heading)}\s*$\n(.*?)(?=^##\s|\Z)",
        text,
        re.MULTILINE | re.DOTALL,
    )
    return match.group(1).strip() if match else None


def is_osor(fields: dict[str, str]) -> bool:
    return "Country Intelligence Report" in fields.get("document-source-title", "")


def is_unknown(body: str) -> bool:
    return body.startswith("Not known.")


def require_source_fields(fields: dict[str, str], relative: Path, errors: list[str]) -> None:
    for field in SOURCE_FIELDS:
        if not fields.get(field):
            errors.append(f"{relative}: missing {field}")


def validate_international_primary_source(
    path: Path,
    text: str,
    relative: Path,
    errors: list[str],
) -> None:
    targets = re.findall(r"\]\((\.\./\.\./[^/]+/osor-country-report\.md)\)", text)
    if not targets:
        errors.append(f"{relative}: missing links to the collected country reports")


def validate_index(path: Path, country_dir: Path, kind: str) -> None:
    relative = path.relative_to(ROOT)
    errors = []
    if not path.exists():
        ERRORS.append(f"{relative}: missing index")
        return
    text = path.read_text(encoding="utf-8")
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", path.parent.name):
        errors.append(f"{relative}: folder must use lowercase dashes")
    fields = parse_frontmatter(text, relative, errors)
    if not fields.get("title"):
        errors.append(f"{relative}: missing title")

    international = kind in INTERNATIONAL_KINDS
    report = None if international else country_dir / "osor-country-report.md"
    if international:
        sources = section_body(text, "## Sources")
        if not sources:
            errors.append(f"{relative}: missing or empty Sources section")
        if kind == "international-organization":
            validate_international_primary_source(path, text, relative, errors)
    elif report.exists():
        expected_link = "osor-country-report.md" if kind == "country" else "../osor-country-report.md"
        if expected_link not in text:
            errors.append(f"{relative}: missing link to {expected_link}")

    bodies = []
    for heading in INDEX_SECTIONS:
        body = section_body(text, heading)
        if body is not None:
            body = re.split(
                r"(?:^|\n)Source:\s*\[OSOR country report\]",
                body,
                maxsplit=1,
            )[0].strip()
        if body is None:
            errors.append(f"{relative}: missing section {heading}")
            continue
        if not body:
            errors.append(f"{relative}: empty section {heading}")
        if "Not stated in the report." in body:
            errors.append(f"{relative}: use `Not known.` for unanswered README fields")
        bodies.append(body)
    if kind in {"organization", "international-organization"} and bodies:
        if all(is_unknown(body) for body in bodies):
            errors.append(f"{relative}: organization index has no explicitly answered field")
    if kind in {"country", "international"}:
        for heading in REPORT_SECTIONS:
            if re.search(rf"^{re.escape(heading)}\s*$", text, re.MULTILINE):
                errors.append(f"{relative}: report section belongs in osor-country-report.md: {heading}")
        for organization_index in sorted(country_dir.glob("*/index.md")):
            target = f"{organization_index.parent.name}/index.md"
            if target not in text:
                errors.append(f"{relative}: missing link to organization index {target}")
    ERRORS.extend(errors)


def validate_report(path: Path) -> None:
    relative = path.relative_to(ROOT)
    errors = []
    text = path.read_text(encoding="utf-8")
    fields = parse_frontmatter(text, relative, errors)
    if not fields.get("title"):
        errors.append(f"{relative}: missing title")
    require_source_fields(fields, relative, errors)
    for heading in REPORT_SECTIONS:
        body = section_body(text, heading)
        if body is None:
            errors.append(f"{relative}: missing section {heading}")
        elif not body:
            errors.append(f"{relative}: empty section {heading}")
    url = fields.get("document-source-url", "").strip("\"'")
    if url and url not in text.split("---", 2)[-1]:
        errors.append(f"{relative}: canonical source URL is not linked in the report body")
    ERRORS.extend(errors)


def validate_navigation(country_dirs: list[Path], international_dir: Path | None) -> None:
    path = ROOT / "organizations" / "index.md"
    relative = path.relative_to(ROOT)
    if not path.exists():
        ERRORS.append(f"{relative}: missing country navigation")
        return
    text = path.read_text(encoding="utf-8")
    ospo_body = section_body(text, OSPO_HEADING)
    if ospo_body is None:
        ERRORS.append(f"{relative}: missing section {OSPO_HEADING}")
    elif not ospo_body:
        ERRORS.append(f"{relative}: empty section {OSPO_HEADING}")

    main_text = text.split(f"\n{OSPO_HEADING}", 1)[0]
    country_text, marker, international_text = main_text.partition("\n## International organizations\n")
    country_targets = re.findall(r"\[[^]]+\]\(([^)]+)\)", country_text)
    linked_countries = {
        target for target in country_targets
        if not target.startswith(("https://", "http://")) and target.endswith("/index.md")
    }
    expected_countries = {f"{country_dir.name}/index.md" for country_dir in country_dirs}
    for target in sorted(expected_countries - linked_countries):
        ERRORS.append(f"{relative}: missing link to {target}")
    for target in sorted(linked_countries - expected_countries):
        ERRORS.append(f"{relative}: link has no country index: {target}")

    linked_international = set()
    if marker:
        international_targets = re.findall(r"\[[^]]+\]\(([^)]+)\)", international_text)
        linked_international = {
            target for target in international_targets
            if not target.startswith(("https://", "http://")) and target.endswith("/index.md")
        }
    expected_international = {"international/index.md"} if international_dir else set()
    for target in sorted(expected_international - linked_international):
        ERRORS.append(f"{relative}: missing link to {target}")
    for target in sorted(linked_international - expected_international):
        ERRORS.append(f"{relative}: link has no international index: {target}")
    if any("osor-country-report.md" in target for target in re.findall(r"\[[^]]+\]\(([^)]+)\)", main_text)):
        ERRORS.append(f"{relative}: separate OSOR reports must not be added to navigation")


def validate_links_and_references(paths: list[Path]) -> None:
    for path in paths:
        if not path.exists():
            continue
        relative = path.relative_to(ROOT)
        text = path.read_text(encoding="utf-8")
        definitions = set(re.findall(r"^\[([^]]+)\]:\s*\S+", text, re.MULTILINE))
        for label, target in re.findall(r"\[([^]]+)\]\[([^]]*)\]", text):
            reference = target or label
            if reference not in definitions:
                ERRORS.append(f"{relative}: undefined Markdown reference {reference}")
        targets = re.findall(r"(?<!!)\[[^]]*\]\(([^)]+)\)", text)
        targets += re.findall(r"^\[[^]]+\]:\s*(\S+)", text, re.MULTILINE)
        for target in targets:
            target = target.strip().split()[0].strip("<>")
            if target.startswith(("https://", "http://", "mailto:", "#", "data:")):
                continue
            target = target.split("#", 1)[0]
            if target and not (path.parent / target).resolve().exists():
                ERRORS.append(f"{relative}: broken relative link: {target}")


def validate_artifacts() -> None:
    for folder in (ROOT / "organizations", ROOT / "tools"):
        for path in folder.rglob("*"):
            if not path.is_file():
                continue
            relative = path.relative_to(ROOT)
            if "__pycache__" in path.parts or path.suffix in {".pyc", ".pdf"}:
                ERRORS.append(f"{relative}: temporary or binary artifact must not be committed")


def main() -> int:
    global ERRORS
    ERRORS = []
    organizations = ROOT / "organizations"
    all_dirs = sorted(path for path in organizations.iterdir() if path.is_dir())
    country_dirs = [path for path in all_dirs if path.name != "international"]
    international_dir = organizations / "international"
    if not country_dirs:
        print("No country directories found.", file=sys.stderr)
        return 1

    osor_dirs = []
    for country_dir in country_dirs:
        index = country_dir / "index.md"
        report = country_dir / "osor-country-report.md"
        index_text = index.read_text(encoding="utf-8") if index.exists() else ""
        if report.exists() or "Country Intelligence Report" in index_text:
            osor_dirs.append(country_dir)

    content_paths = [organizations / "index.md"]
    organization_count = 0
    for country_dir in osor_dirs:
        index = country_dir / "index.md"
        report = country_dir / "osor-country-report.md"
        validate_index(index, country_dir, "country")
        content_paths.append(index)
        if report.exists():
            validate_report(report)
            content_paths.append(report)
        for organization_index in sorted(country_dir.glob("*/index.md")):
            validate_index(organization_index, country_dir, "organization")
            content_paths.append(organization_index)
            organization_count += 1

    international_count = 0
    if international_dir.exists():
        index = international_dir / "index.md"
        validate_index(index, international_dir, "international")
        content_paths.append(index)
        for organization_index in sorted(international_dir.glob("*/index.md")):
            validate_index(organization_index, international_dir, "international-organization")
            content_paths.append(organization_index)
            international_count += 1

    validate_navigation(country_dirs, international_dir if international_dir.exists() else None)
    validate_links_and_references(content_paths)
    validate_artifacts()
    if ERRORS:
        print("\n".join(ERRORS), file=sys.stderr)
        return 1
    print(
        f"Validated {len(osor_dirs)} OSOR country folders, "
        f"{organization_count} country organization indexes, "
        f"{international_count} international organization indexes, and navigation."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
