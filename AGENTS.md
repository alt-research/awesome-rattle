# AGENTS.md

[README.md](README.md) is the catalog. This repository maintains documentation for the Rattle ecosystem. The upstream Rattle compiler and libraries have their own repositories and test suites.

## Writing across the repository

Do not use middle dots or inline bullets as separators on either site or in documentation. Use natural sentences for requirements and summaries, parentheses for counts, and spacing or lists for navigation. Apply the same rule to generated text, including templates and CSS content.

## Coordinating library rewrites

Read the [rewrite tracker](REWRITES.md) on the latest master and check pending claims before starting a port. Use a unique work label when several contributors share a GitHub account. Claim only an open row, preserve its number and update its progress and the summary counts together. Proposed ports stay out of the library catalog and package index until reviewed.

## Editing the catalog

- Check the [inclusion criteria](CONTRIBUTING.md#what-qualifies) for new listings. Apply the [catalog review standard](CONTRIBUTING.md#review-a-new-repository) and [review outcomes](CONTRIBUTING.md#review-outcomes) to inclusion requests and corrections. Link to the upstream project and confirm its purpose from its documentation.
- Use the existing sections and keep library entries alphabetical within each section. Preserve the centered header and update the contents when headings change.
- Keep proof labels tied to the property, functions, and version described by the source. For new or changed classifications, record the upstream evidence in [Proof sources](PROOF_SOURCES.md).
- When library entries or proof labels change, update the coverage summary, percentages, and both metrics badges in the same change. The application examples are outside the library totals.

## Designing the library catalog

- Help developers find libraries and compare proof coverage. Show search, filters and library entries in the first viewport. Give beginners a short path to the first example, tools and guides.
- Write in a calm, precise tone. Make each claim traceable to a source and give limitations the same prominence as capabilities.
- Use the visual style of a printed technical index, with dark ink on warm paper, blue navigation and a serif title. Avoid promotional banners, decorative statistics, gradients and repeated cards.
- Align library names, descriptions and proof scopes for comparison. State each scope in text. Keep long names and caveats readable on narrow screens.
- Generate the entries, counts and illustration from the same catalog data. Draw one sheet per library and exclude application examples from the totals.
- Keep controls keyboard accessible and the static catalog usable without JavaScript.

## Pull requests

Open maintainer-requested pull requests ready for review by default. Use squash merge for maintainer-requested merges.

## Checking a change

Run `python3 .github/scripts/check-readme.py` and `git diff --check` from the repository root. Preview the changed Markdown on GitHub and open any links you added or changed.

## GitHub Pages

The site builds its catalog from the README. When changing the site, install `site/requirements.txt` in a virtual environment and run `python site/build.py /tmp/awesome-rattle-site`. Serve the output directory with `python -m http.server --directory /tmp/awesome-rattle-site` and check the library filters.
