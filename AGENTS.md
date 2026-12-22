# AGENTS.md

[README.md](README.md) is the catalog. This repository maintains documentation for the Rattle ecosystem. The upstream Rattle compiler and libraries have their own repositories and test suites.

## Editing the catalog

- Follow the [contribution guide](CONTRIBUTING.md). Link to the upstream project and confirm its purpose from its documentation.
- Use the existing sections and keep library entries alphabetical within each section. Preserve the centered header and update the contents when headings change.
- Keep proof labels tied to the property, functions, and version described by the source. Keep the credit to [PQ Tracker (pqtracker.xyz)](https://pqtracker.xyz/) for the labels first compiled there. Its Rattle page has moved here, so for new or changed classifications, link the relevant upstream proof notes and keep the summary’s attribution accurate.
- When library entries or proof labels change, update the coverage summary, percentages, and both metrics badges in the same change. The application examples are outside the library totals.

## Pull requests

Open maintainer-requested pull requests ready for review by default. Use squash merge for maintainer-requested merges.

## Checking a change

Run `python3 .github/scripts/check-readme.py` and `git diff --check` from the repository root. Preview the changed Markdown on GitHub and open any links you added or changed.

## GitHub Pages

The site builds its catalog from the README. When changing the site, install `site/requirements.txt` in a virtual environment and run `python site/build.py /tmp/awesome-rattle-site`. Serve the output directory with `python -m http.server --directory /tmp/awesome-rattle-site` and check the library filters.
