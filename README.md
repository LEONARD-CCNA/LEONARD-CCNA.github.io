# Leonard Kiprotich — Portfolio

Personal portfolio site for **Leonard Kiprotich (LEOKIP)**: IT support, data analytics and software development, based in Nairobi, Kenya.

**Live site:** https://leonard-ccna.github.io

## Features

- Static site with no build step: plain HTML, CSS and JavaScript
- Hand-written case studies for every featured project, plus a list of earlier projects and coursework
- Every project on the page links to a public repository; nothing is listed before it exists on GitHub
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
| Case studies | the `.case` articles in `index.html` |
| Earlier projects and coursework | the `.repo-list` in `index.html` |
| Colours and fonts | CSS variables at the top of `style.css` |
| About, skills, education | `index.html` |
| Link preview image | `assets/og.png` (1200 × 630) |

## Deploy

1. Push to a repo named `LEONARD-CCNA.github.io`.
2. Go to **Settings → Pages**, set the source to **Deploy from a branch**, then choose **main / root**.
3. The site goes live at `https://leonard-ccna.github.io` within a minute or two.

## License

MIT
