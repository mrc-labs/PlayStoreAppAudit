#!/usr/bin/env python3
"""Refresh code-derived documentation; --check rejects drift without writing."""

from __future__ import annotations

import argparse
import ast
import re
import subprocess
import tomllib
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def replace_block(text: str, name: str, content: str) -> str:
    start = f"<!-- generated:{name} -->"
    end = f"<!-- /generated:{name} -->"
    pattern = re.compile(re.escape(start) + r"\n.*?\n" + re.escape(end), re.DOTALL)
    result, count = pattern.subn(lambda _: f"{start}\n{content}\n{end}", text)
    if count != 1:
        raise ValueError(f"Expected exactly one generated {name} block")
    return result


def generated_documents() -> dict[Path, str]:
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    identity_tree = ast.parse((ROOT / "playstore_app_audit/product_identity.py").read_text(encoding="utf-8"))
    identity = {
        node.targets[0].id: ast.literal_eval(node.value)
        for node in identity_tree.body
        if isinstance(node, ast.Assign)
        and isinstance(node.targets[0], ast.Name)
        and node.targets[0].id in {"DISPLAY_NAME", "TECHNICAL_NAME"}
    }
    readme_path = ROOT / "README.md"
    readme = readme_path.read_text(encoding="utf-8")
    readme = re.sub(
        r"\A# [^\n]+", f"# {identity['DISPLAY_NAME']} _({identity['TECHNICAL_NAME']})_", readme
    )
    readme = replace_block(readme, "description", project["description"])
    readme = replace_block(
        readme,
        "identity",
        f"The visible name is {identity['DISPLAY_NAME']}; the repository/executable slug remains "
        f"`{identity['TECHNICAL_NAME']}` and the Python project is `{project['name']}` for compatibility.",
    )
    headings = re.findall(r"^## (.+)$", readme, re.MULTILINE)
    toc = "\n".join(
        f"- [{heading}](#{heading.lower().replace(' ', '-')})"
        for heading in headings
        if heading != "Table of Contents"
    )
    readme = replace_block(readme, "toc", toc)
    owners = " and ".join(author["name"] for author in project["authors"])
    readme = replace_block(
        readme,
        "license",
        f"[{project['license']}](LICENSE), owned by {owners} and contributing copyright holders. "
        "Third-party components retain their respective licenses; see the notices included with each package.",
    )
    development_path = ROOT / "docs/how-to/development.md"
    development = development_path.read_text(encoding="utf-8")
    python_minor = re.fullmatch(r">=(\d+\.\d+)", project["requires-python"])
    if python_minor is None:
        raise ValueError("Review the development instructions for the new Python requirement")
    development = replace_block(
        development, "python", f"Use supported stable Python {python_minor[1]}. From the repository root:"
    )
    return {readme_path: readme, development_path: development}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if generated fields differ")
    parser.add_argument("--review-date", type=date.fromisoformat, help="Date of a completed README review")
    parser.add_argument("--review-commit", help="Commit actually read during that review")
    args = parser.parse_args()
    if bool(args.review_date) != bool(args.review_commit) or (args.check and args.review_date):
        parser.error("Supply --review-date and --review-commit together, without --check")
    documents = generated_documents()
    if args.review_date:
        commit = subprocess.check_output(
            ["git", "rev-parse", "--verify", "--short", f"{args.review_commit}^{{commit}}"],
            cwd=ROOT,
            text=True,
        ).strip()
        path = ROOT / "README.md"
        documents[path], count = re.subn(
            r"^Last reviewed on .+ at commit [0-9a-f]+\. This README may be out of date; "
            r"the code is the source of truth\.$",
            f"Last reviewed on {args.review_date} at commit {commit}. This README may be out of date; "
            "the code is the source of truth.",
            documents[path],
            flags=re.MULTILINE,
        )
        if count != 1:
            raise ValueError("Expected exactly one README review status line")
    stale = []
    for path, expected in documents.items():
        if path.read_text(encoding="utf-8") != expected:
            stale.append(path.relative_to(ROOT).as_posix())
            if not args.check:
                path.write_text(expected, encoding="utf-8", newline="\n")
    if args.check and stale:
        print("Generated documentation is stale: " + ", ".join(stale))
        print("Run python tools/generate_readme.py, then review the prose and update its review status.")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
