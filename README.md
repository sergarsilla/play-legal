# play-legal

Static terms-of-service pages for the Google Play apps published by this developer account,
served with GitHub Pages from `docs/`.

## Update

1. Edit `apps.json` (publisher details, one entry per app, feature flags that switch sections on).
2. Run `python3 build.py` to regenerate `docs/`.
3. Commit both the data and the generated pages.

Each app's terms live at `https://<user>.github.io/play-legal/terms/<slug>/`; apps flagged with
`privacy_page` also get a privacy policy at `.../privacy/<slug>/`.
