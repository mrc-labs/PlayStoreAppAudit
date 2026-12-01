# Develop and check Store App Audit

<!-- generated:python -->
Use supported stable Python 3.14. From the repository root:
<!-- /generated:python -->

```bash
python -m pip install -r requirements-dev.txt
python main.py
python -m pytest
ruff check playstore_app_audit tests main.py
```

Prefer supported official packages, wheels and Actions; custom builds require
a demonstrated need. See [Building](../BUILDING.md),
[Architecture](../ARCHITECTURE.md),
[component policy](../RELEASE_COMPONENT_FRESHNESS.md) and
[Roadmap](../ROADMAP.md). Release provenance and verification are in the
[v2.4.0 audit](../V2_4_RELEASE_PREP.md).

## Maintain the README

The [README](../../README.md) follows the
[Standard Readme layout](https://github.com/RichardLitt/standard-readme).
Product names, project description, license identifier/owners and the Python
baseline come from code and `pyproject.toml`; its table of contents comes from
its headings. The existing screenshot tool generates the synthetic gallery.
Release/publication claims and behavior descriptions still need human review;
the package version alone does not establish publication.

Regenerate these fields after a relevant change:

```bash
python tools/generate_readme.py
python tools/generate_readme.py --check
```

After rereading the affected code and prose, stamp the actual review date and
the last commit read, for example for the review that introduced this page:

```bash
python tools/generate_readme.py --review-date 2026-12-01 --review-commit e40b908
```

Use the actual date and reviewed commit for later reviews. Keep the README
changes and status line in the same commit. Pytest checks the generated fields
to reject drift. Regenerate [OPEN.md](../../OPEN.md) at session end and review
every public change and the commit message for private information before
committing.
