"""Validate repository foundation; does not build or test firmware."""
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    "README.md", "LICENSE", "NOTICE", "CONTRIBUTING.md", "SECURITY.md",
    "CHANGELOG.md", ".gitignore", ".editorconfig", ".gitattributes",
    "docs/KAORI-SEEED-BLUEPRINT.md", "docs/DEVELOPMENT.md", "docs/TESTING.md",
    "docs/hardware/ACCEPTANCE.md", "assets/branding/kaori-seeed-logo.svg",
    ".github/pull_request_template.md", ".github/ISSUE_TEMPLATE/engineering.md",
    ".github/ISSUE_TEMPLATE/config.yml",
    "firmware/README.md", "firmware/CMakeLists.txt", "firmware/main/CMakeLists.txt",
    "firmware/main/main.cpp", "firmware/sdkconfig.defaults",
    "firmware/.vscode/extensions.json", "firmware/.vscode/settings.json",
    ".github/workflows/quality.yml", ".github/CODEOWNERS", ".github/dependabot.yml",
    "docs/engineering/DELIVERY.md", "docs/engineering/QUALITY.md",
    "docs/engineering/RELEASE.md", "tests/unit/test_check_repository.py",
    "firmware/sdk-image.txt", ".github/workflows/candidate.yml",
    "scripts/package_candidate.py", "tests/unit/test_package_candidate.py",
    ".clang-format", "scripts/check_cpp.sh",
)


def main():
    errors = []
    for name in REQUIRED:
        if not (ROOT / name).is_file() or not (ROOT / name).stat().st_size:
            errors.append(f"Missing or empty: {name}")
    for name in REQUIRED:
        path = ROOT / name
        if not path.is_file() or path.suffix != ".md":
            continue
        text = path.read_text(encoding="utf-8")
        text = re.sub(r"```.*?```", "", text, flags=re.S)
        links = re.findall(r"\]\(([^\s)]+)\)", text)
        links += re.findall(r'(?:href|src)="([^"]+)"', text)
        for link in links:
            url = urlsplit(link)
            if url.scheme or url.netloc or not url.path:
                continue
            target = (path.parent / unquote(url.path)).resolve()
            if not target.is_relative_to(ROOT) or not target.exists():
                errors.append(f"{name}: missing or unsafe local link {link}")
    logo = ROOT / "assets/branding/kaori-seeed-logo.svg"
    if logo.is_file():
        try:
            root = ElementTree.parse(logo).getroot()
            if root.tag != "{http://www.w3.org/2000/svg}svg" or not root.get("viewBox"):
                errors.append("Invalid SVG root or missing viewBox")
        except ElementTree.ParseError as exc:
            errors.append(f"Invalid SVG: {exc}")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("Repository foundation checks passed (not firmware or hardware acceptance).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
