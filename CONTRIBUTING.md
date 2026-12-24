# Contributing to Awesome Rattle

Add a Rattle library, tool, example, or learning resource that someone can inspect and use. Corrections to descriptions, links, and proof classifications are welcome.

Planning a port? [Find an open library and claim it](REWRITES.md) before starting. Keep the row up to date so another contributor can pick up a different library.

## Request project inclusion

1. Check the [catalog](README.md) and [open inclusion requests](https://github.com/alt-research/awesome-rattle/issues?q=is%3Aissue+is%3Aopen+label%3Ainclusion-request) for the project.
2. Open an [inclusion request](https://github.com/alt-research/awesome-rattle/issues/new?template=01-request-inclusion.yml) with the upstream link, its use case, and supporting references. Include the commit or release and proof scope if you know them.
3. A maintainer reviews the request and checks the sources before adding the project. Use the issue to discuss the listing and record any follow-up.

### What qualifies

Each entry should solve a specific problem for a Rattle user or teach something they can apply.

- **Relevant to Rattle or AnTT.** Point to the source or documentation that shows how the project uses them or supports their tooling.
- **Distinct value.** Explain what readers gain beyond existing listings. A fork needs a substantial new capability, with evidence, to warrant a separate entry. Use a correction request to update an existing listing.
- **Ready to use or study.** For software, link public source, a license, setup instructions, and a working example. For a learning resource, link to a complete explanation or example readers can follow.
- **Claims backed by evidence.** Tie proof claims to the relevant revision and proof notes. Identify what was proved, what was tested, and any important limits.

Research previews and small examples qualify when they demonstrate something useful and document their scope.

## Prepare a catalog pull request

1. Link the inclusion issue if one exists. For a new repository, record the [source review](#review-a-new-repository) before merging.
2. Link to the upstream repository or official documentation and place the entry in the closest section. Keep each library table alphabetical by project name.
3. Write one sentence that explains what the project does or when someone would use it. Keep important limitations in the summary.
4. For a library, fill the **Proof** column with the indicator and short label from [Proof coverage](README.md#proof-coverage), such as `🟢&nbsp;Core`. Include the source for the classification in your PR. Add project-specific evidence to [Proof sources](PROOF_SOURCES.md) and explain its scope in the entry. Use **⚪ Unclassified** when the available documentation does not establish a proof scope, and add that label to the summary if needed.
5. Before opening the PR, open the links you changed, preview the README, and run `python3 .github/scripts/check-readme.py`. Update the summary and badge counts when library entries change.

## Review a new repository

A maintainer checks the [inclusion criteria](#what-qualifies) and reviews every new repository before merge. Record the source link, the commit or tag reviewed, and any outstanding concern in the pull request.

1. Confirm that the link leads to the maintainer’s upstream project. Check the owner, fork status, recent history, and links from the project’s official documentation. Use a direct GitHub repository URL for each library.
2. Inspect the public source and license. Read the dependency manifests, install scripts, and workflows as text. Check whether any advertised release can be traced to the source.
3. Check GitHub issues and security advisories for reported problems. Leave the project out if the source is unavailable, the identity is unclear, or you find unresolved suspicious behavior. A missing advisory or a proof label alone gives limited evidence.
4. Review from GitHub or its read-only metadata APIs. Keep candidate scripts, installers, and release binaries out of the catalog review and its CI.

This command can help confirm a candidate’s identity and status:

```sh
gh repo view OWNER/REPO --json url,owner,isPrivate,isFork,isArchived,licenseInfo,pushedAt
```

[OpenSSF Scorecard](https://scorecard.dev/) can provide additional signals about project practices. Use it alongside review of the source and history.

## Review outcomes

- **Eligible.** Open a catalog pull request linked to the issue. Record the reviewed revision, source checks, proof and test scope, and any concrete limitations.
- **Needs evidence.** Reply on the issue with the specific missing link, revision, proof notes, or other evidence that would allow another review.
- **Outside the standard.** Reply on the issue with the applicable criterion and the evidence behind the decision. Link the existing listing or request when the submission is a duplicate.

> Please link the commit you want listed and the proof notes for that revision. That gives us the evidence we need to check the proposed proof label.

Keep issue replies factual and actionable. Check existing replies before posting and add an update only when it gives the contributor new information. Report sensitive security concerns through the appropriate private channel.

## GitHub inclusion automation

Opening an inclusion request triggers [Inclusion intake](.github/workflows/inclusion-intake.yml).
It applies the `inclusion-request` label and reports the upstream link, detected license, and
revision to inspect in the workflow summary.

The [catalog review workflow](.github/workflows/inclusion-review.md) can also run when a
labeled inclusion request or a catalog correction opens. It follows the source review above and may open one PR
limited to catalog documentation or reply once on the issue with the applicable review outcome. A maintainer reviews and merges catalog PRs.

To enable automatic review, configure the repository's `OPENAI_API_KEY` Actions secret
(or an authorized `CODEX_API_KEY`) and set the `INCLUSION_REVIEW_ENABLED` Actions variable
to `true`. This uses the configured OpenAI project's API budget. Review runs recorded
under the repository's Actions tab contain the decision and evidence.

## Report a correction

Use the [catalog issue form](https://github.com/alt-research/awesome-rattle/issues/new?template=catalog-correction.yml). Include the affected entry, the proposed correction, and a source if you have one.
