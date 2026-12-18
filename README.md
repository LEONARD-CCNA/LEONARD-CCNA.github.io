# Leonard Kiprotich — Portfolio

Personal portfolio site for **Leonard Kiprotich (LEOKIP)**: IT support, data analytics and software development, based in Nairobi, Kenya.

**Live site:** https://leonard-ccna.github.io

## Features

- Static site with no build step: plain HTML, CSS and JavaScript
- Projects load live from the GitHub API, sorted by most recent update
- Language filter chips generated from the repos themselves
- Responsive, dark theme, respects `prefers-reduced-motion`
- Falls back to a GitHub link if the API is unavailable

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
| Hide a repo from the grid | add it to `HIDDEN_REPOS` in `app.js` |
| Colours and fonts | CSS variables at the top of `style.css` |
| About, skills, certifications | `index.html` |

Tip: add a **description** and a **website** link to each GitHub repo. The cards show both automatically.

## Deploy

1. Push to a repo named `LEONARD-CCNA.github.io`.
2. Go to **Settings → Pages**, set the source to **Deploy from a branch**, then choose **main / root**.
3. The site goes live at `https://leonard-ccna.github.io` within a minute or two.

## License

MIT
