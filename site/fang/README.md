# Fang site deployment

Build a preview from the repository root.

```sh
sh site/fang/build.sh dist/fang
python3 -m http.server --directory dist/fang 8000
```

## Cloudflare Pages

Create a separate Pages project from `alt-research/awesome-rattle`.

| Setting | Value |
| --- | --- |
| Production branch | `master` |
| Framework preset | None |
| Root directory | Repository root |
| Build command | `sh site/fang/build.sh dist/fang` |
| Build output directory | `dist/fang` |

After checking the Pages preview, add `fang.rattle.to` under the Fang project's
**Custom domains**. Use the generated Pages hostname as the target for the
`fang` CNAME if Cloudflare asks you to create it manually.

Awesome Rattle continues to publish `rattle.to` through its existing GitHub
Pages project. The Fang build publishes only the files in `dist/fang`.

Cloudflare Pages serves the headers defined in `_headers`. The script hashes
cover the inline analytics setup and JSON-LD. If those blocks change, update
the hashes and check the policy in a preview deployment.

[Cloudflare Pages custom domains](https://developers.cloudflare.com/pages/configuration/custom-domains/)
