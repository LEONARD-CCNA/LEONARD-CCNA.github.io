# leonard-ccna.github.io

[![site](https://github.com/LEONARD-CCNA/LEONARD-CCNA.github.io/actions/workflows/site.yml/badge.svg)](https://github.com/LEONARD-CCNA/LEONARD-CCNA.github.io/actions/workflows/site.yml)

The portfolio of **Leonard Kiprotich**: IT support, networking, data and software, from Nairobi, Kenya.

**Live site:** https://leonard-ccna.github.io

## What's on it

- **A network map of my work.** Every project is a host on a VLAN, grouped by the kind of work, the way an office network separates its departments. Point at a host to see what it is; click it to open the project.
- **A working terminal.** Try `help`, `show vlan brief`, `ping snapback`, `traceroute ios-config-toolkit` or `contact`. Pings and traceroutes send a packet across the map.
- **A page for every project**: the problem, what it does, how it works, how to run it, which courses it puts into practice, and its known limits.
- **Where each project comes from**: every KCA University, Cisco and Google course linked to the projects that use it.
- **A resume to download**, built from the same facts as the site so the two can't disagree.

Each VLAN has its own patch-cable colour (red for security, blue for networking, yellow for IT support, pink for data, cyan for apps), and it follows a project from the map to its card and its page.

## How it's built

Plain HTML, CSS and JavaScript, with no framework and nothing to install for visitors. A small Python script writes the pages:

```text
tools/content.py   everything the site says: projects, courses, skills, certificates
tools/build.py     turns it into index.html, 404.html and projects/<name>/index.html
tools/check.py     checks every local link, image and id, and that the resume still matches the site
tools/resume.py    prints the resume to assets/Leonard-Kiprotich-Resume.pdf (needs Google Chrome)
css/site.css       the design
js/site.js         Nairobi clock, project filters, "Copy email"
js/console.js      the network map and the terminal
```

The network map is drawn as SVG links when the page is built, so it works without JavaScript; the script only adds the packets and the details on hover. On a phone it becomes a list. Everything works with the keyboard, and moving packets are switched off for anyone who has asked their system to reduce motion.

Fonts (Archivo and IBM Plex Mono, both under the SIL Open Font License) are served from this site, trimmed to the characters and weights the pages use.

## Change it

```bash
# edit tools/content.py, then:
pip install pillow
python tools/build.py
python tools/resume.py         # when projects, test counts or the status change
python tools/check.py
python -m http.server 8000     # open http://localhost:8000
```

CI rebuilds the pages on every push and fails if the committed HTML doesn't match `content.py`, or if any link is broken.

## License

Code: MIT. Text and photo: © Leonard Kiprotich.
