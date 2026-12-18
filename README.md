# Leonard Kiprotich — Portfolio

Personal portfolio site for **Leonard Kiprotich (LEOKIP)**: IT support, data analytics and software development, based in Nairobi, Kenya.

**Live site:** https://leonard-ccna.github.io

## Features

- Static site with no build step: plain HTML, CSS and JavaScript
- Four hand-written case studies, plus a live list of other repos from the GitHub API
- Caches the API response for an hour and falls back to `repos.json` if GitHub is unavailable
- Responsive down to small phones, keyboard-accessible, print-friendly
- Open Graph preview image, structured data for search engines, and a custom 404 page

## Run locally

```bash
git clone https://github.com/LEONARD-CCNA/LEONARD-CCNA.github.io.git
cd LEONARD-CCNA.github.io
python -m http.server 8000
# open http://localhost:8000
```

## Customise

| What | Where |
|---|---|
| GitHub username | `GITHUB_USER` in `app.js` |
| Hide a repo from the list | add it to `HIDDEN` in `app.js` |
| Repos shown as case studies | `FEATURED` in `app.js`, and the `.case` articles in `index.html` |
| Colours and fonts | CSS variables at the top of `style.css` |
| About, skills, education | `index.html` |
| Link preview image | `assets/og.png` (1200 × 630) |

Tip: add a **description** and a **website** link to each GitHub repo. The cards show both automatically.

## Deploy

1. Push to a repo named `LEONARD-CCNA.github.io`.
2. Go to **Settings → Pages**, set the source to **Deploy from a branch**, then choose **main / root**.
3. The site goes live at `https://leonard-ccna.github.io` within a minute or two.

## License

MIT
