# rsrl-iust.github.io

Source of the RSRL website, Iran University of Science and Technology.
Built with Hugo, published to GitHub Pages at https://rsrl-iust.github.io/.

## Build locally

Requires Hugo extended 0.170.1 (the version pinned in `.github/workflows/deploy.yml`).

```
hugo server
```

Open http://localhost:1313/. The Farsi site is at `/`, the English site at `/en/`.
The development server also builds `/dev/type-test/`, a side-by-side comparison of
the two Farsi typefaces. Production builds leave it out.

Production build:

```
hugo --environment production --gc --minify
```

## Layout

| Path | Contents |
|---|---|
| `content/` | Pages. `*.fa.md` Farsi, `*.en.md` English, same folder for both. |
| `data/publications.yaml` | Publications, filled from DOIs by `scripts/fetch_dois.py` |
| `data/people.yaml` | Lab members (People page not built yet) |
| `layouts/` | Templates. No third-party theme. |
| `assets/css/main.css` | The only stylesheet |
| `static/fonts/` | Self-hosted IBM Plex and Vazirmatn (SIL Open Font License, see licence files) |
| `i18n/` | Interface strings per language |
