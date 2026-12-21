# Contributing to Awesome Rattle

Add a Rattle library, tool, example, or learning resource that someone can inspect and use. Corrections to descriptions, links, and proof classifications are welcome.

## Suggest an addition

1. Check the [README](README.md) and open pull requests for the project.
2. Link to the upstream repository or official documentation and place the entry in the closest section. Keep library entries alphabetical by project name.
3. Write one sentence that explains what the project does or when someone would use it.
4. For a library, end the description with a [proof coverage](README.md#proof-coverage) label in italic parentheses, like `(*Memory safety*)`. Include the source for the classification in your PR. If the source differs from the coverage summary, link it in the entry and explain the scope it covers. Use **Unclassified** when the available documentation does not establish a proof scope, and add that label to the summary if needed.
5. Before opening the PR, open the links you changed, preview the README, and run `python3 .github/scripts/check-readme.py`. Update the summary and badge counts when library entries change.

## Report a correction

Use the [catalog issue form](https://github.com/alt-research/awesome-rattle/issues/new?template=catalog-correction.yml). Include the affected entry, the proposed correction, and a source if you have one.
