# Publishing this replica

Target: a GitHub repository on the owner's account, then a Cloudflare Pages project.

## GitHub

Repository name: `makingsoftware-replica`

Contents: this folder as-is (`site/`, `serve.py`, `run.sh`, `README.md`,
`verify.py`, `interact_test.py`, `legacy-hand-built/`). `verify/` screenshots
and `_vercel/` metadata are gitignored and not published.

The three lesson videos under `site/course/` are 36 MB in total. They are part
of the site and are included; if the repository is public and that is a concern,
drop them and keep the rest.

## Cloudflare Pages

The site is static but needs two things a bare static host does not do, both
handled by `site/_worker.js` (Pages advanced mode):

1. `/_next/image?url=...` - the site's own JavaScript loads every illustration
   through Next's image proxy at runtime. The worker maps the request through
   `site/_data/media_map.json` to the captured file in `/media/`.
2. `_next/static/chunks/app/chapters/%5B...slug%5D/...` - stored on disk as
`_slug_/` and rewritten by the worker (the literal bracket dir was served as
HTML on Pages and crashed chapter pages with a ChunkLoadError); formerly literal
   percent-encoded chunk names; retried re-encoded when the first lookup 404s.

Deploy, from the repository root:

```sh
npx wrangler pages deploy site --project-name makingsoftware-replica --branch main
```

Project name `makingsoftware-replica` gives `makingsoftware-replica.pages.dev`.
No build step, no build command, output directory `site`. Verified locally with
`npx wrangler pages dev ./site`: home, a chapter page, the course page, a
proxied illustration and a `%5B...slug%5D` chunk all return 200.

The replica mirrors only what the public site serves. Chapters behind the
$99 early-access paywall are truncated exactly as the live site truncates them
for an anonymous browser; nothing was bypassed and there is no login, checkout
or license validation in here.
