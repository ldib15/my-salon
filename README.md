# My Salon — v1.0

An unofficial personal reading room inspired by the former Salon magazine. No backend server, accounts, API keys, trackers, or external JavaScript. The static website runs locally and on GitHub Pages. GitHub Actions fetches public headlines hourly (schedules may be delayed), not the browser. No paywall bypass, full article copying, or scraping of blocked pages.

## Try it now
Extract the entire ZIP. Open `index.html` in your browser. The included starter edition contains two verified articles announcing Salon’s closure / a writer's relocation; it is not a live feed snapshot. Writer links work immediately. Live updates require the GitHub workflow. Local copies are offline snapshots, not auto-updating.

## Publish (once)
1. Create a new **public** GitHub repository named `my-salon`, with default branch `main`. You can initialize it with a README if desired.
2. Upload the extracted contents to the root, including the hidden `.github/workflows/pages.yml` directory and `scripts/update.py`. GitHub Desktop or Git is easiest. If using the browser uploader, check that both folders actually arrived; if `.github` is omitted, use Add file > Create new file, enter `.github/workflows/pages.yml` and paste the supplied YAML.
3. In repository Settings > Pages > Build and deployment, select **GitHub Actions** as the source.
4. Open Actions > Refresh and publish My Salon > Run workflow > main. If required, enable workflows first. Once the run succeeds, open the URL displayed by the deployment, normally `https://YOUR-USERNAME.github.io/my-salon/`.
5. The hourly schedule updates the published edition automatically. Refresh edition reloads the published snapshot, not the publisher feeds on demand. For an immediate feed collection, run the workflow manually. GitHub may disable schedules for inactive public repositories after 60 days; re-enable if needed.

## What’s included
17 writers: 13 Salon alumni/contributors and 4 additional voices. 14 have candidate RSS/Atom feeds; 3 have direct links only. Writer destinations researched December 15, 2026; feed endpoints follow standard publisher conventions and have not been live-tested in this environment. The first GitHub run will report success/failure per source. Some author feeds may be sparse or no longer active. Author filters are deliberately strict for multi-author sites; missing bylines may result in no matches rather than misattribution.

Follow/unfollow, topic and author filters, headline search, unread and saved views. Saves and preferences are browser-local (not synced). Direct publisher links open in a new tab. No article photographs or excerpts are copied, to keep the public site lightweight and avoid rights issues.

## Add writers later
Edit `sources.json` in GitHub. Each record needs a unique `id`, name, publication, category, site, feed (empty string for link-only), group, and optional `match` (required byline substring for multi-author feeds). Saving to main triggers an update. The UI directory updates from the generated data. You can change a feed URL without editing application code. Up to 50 headlines per source are retained from successful earlier editions, using GitHub Actions cache (subject to eviction). Failed feeds are reported without removing previous headlines. Saved items remain on the browser even if they age out of the feed.

## Sources for writer research
- Salon closure: https://www.salon.com/2026/11/05/goodbye-from-salon/
- Alumni: https://prospect.org/2026/11/09/death-of-salon-life-of-the-prospect-media-ownership/ and https://sfstandard.com/2026/11/20/life-death-internet-s-first-magazine/
- DeVega relocation: https://www.chaunceydevega.com/2026/11/after-31-years-saloncom-is-shutting.html
- Digby: https://digbysblog.net/2026/11/05/some-sad-news/
- Karem: https://www.salon.com/writer/brian-karem and https://brianjkarem.substack.com/
- Williams: https://www.maryelizabethwilliams.net/ and https://maryelizabethw.substack.com/about
- Froomkin: https://www.salon.com/writer/dan_froomkin and https://presswatchers.org/author/froomkin/
- Other current publication links are in sources.json. Michelle Goldberg’s NYT page could not be independently opened in the research environment.

GitHub Pages documentation: https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages
