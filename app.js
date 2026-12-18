// Portfolio script: lists GitHub repos that aren't featured above, and wires up "Copy email".
const GITHUB_USER = "LEONARD-CCNA";

// Featured as case studies on the page, so left out of "More on GitHub".
const FEATURED = ["logsentry", "lan-inventory", "ios-config-toolkit", "endpoint-health", "onboard-offboard", "snapback", "ARTIFICIAL-INTELLIGENCE-ASSIGNMENT-3", "Hikers-tv-update-", "JAVASCRIPT"];
// The site and profile repos, plus repos that are still empty.
const HIDDEN = ["LEONARD-CCNA", "LEONARD-CCNA.github.io", "CHATBOT", "DJANGO", "finity"];

const CACHE_KEY = "gh-repos-cache";
const CACHE_MS = 60 * 60 * 1000; // 1 hour

const listEl = document.getElementById("repos");
document.getElementById("year").textContent = new Date().getFullYear();

function prettyName(name) {
  return name.replace(/[-_]+/g, " ").trim();
}

function updated(iso) {
  const d = new Date(iso);
  return `Updated ${d.toLocaleDateString("en-GB", { month: "short", year: "numeric" })}`;
}

function el(tag, attrs = {}, text) {
  const node = document.createElement(tag);
  Object.entries(attrs).forEach(([k, v]) => node.setAttribute(k, v));
  if (text !== undefined) node.textContent = text;
  return node;
}

function readCache() {
  try {
    const c = JSON.parse(localStorage.getItem(CACHE_KEY));
    if (c && Date.now() - c.time < CACHE_MS) return c.data;
  } catch (_) {}
  return null;
}

function writeCache(data) {
  try { localStorage.setItem(CACHE_KEY, JSON.stringify({ time: Date.now(), data })); } catch (_) {}
}

async function fetchRepos() {
  const cached = readCache();
  if (cached) return cached;
  try {
    const res = await fetch(`https://api.github.com/users/${GITHUB_USER}/repos?per_page=100&sort=pushed`);
    if (!res.ok) throw new Error(`GitHub API ${res.status}`);
    const data = await res.json();
    writeCache(data);
    return data;
  } catch (err) {
    // Rate-limited or offline: use the snapshot that ships with the site.
    const res = await fetch("repos.json");
    if (!res.ok) throw new Error("No snapshot available");
    return res.json();
  }
}

function render(repos) {
  listEl.innerHTML = "";
  repos.forEach((repo) => {
    const li = el("li");
    li.appendChild(el("a", { href: repo.homepage || repo.html_url, target: "_blank", rel: "noopener" }, prettyName(repo.name)));
    if (repo.description) li.appendChild(el("p", { class: "repo-desc" }, repo.description));
    const facts = [repo.language, updated(repo.pushed_at)].filter(Boolean).join(", ");
    li.appendChild(el("p", { class: "repo-facts" }, facts));
    listEl.appendChild(li);
  });
}

function showError() {
  listEl.innerHTML = "";
  const li = el("li", { class: "repo-loading" }, "The repository list didn't load. ");
  li.appendChild(el("a", { href: `https://github.com/${GITHUB_USER}?tab=repositories`, target: "_blank", rel: "noopener" }, "See all repositories on GitHub"));
  listEl.appendChild(li);
}

fetchRepos()
  .then((data) => {
    const repos = data.filter((r) => !r.fork && !FEATURED.includes(r.name) && !HIDDEN.includes(r.name));
    repos.length ? render(repos) : showError();
  })
  .catch(showError);

// Copy email
const copyBtn = document.querySelector(".copy");
const copyStatus = document.querySelector(".copy-status");
if (copyBtn) {
  copyBtn.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(copyBtn.dataset.copy);
      copyStatus.textContent = "Email copied";
    } catch (_) {
      copyStatus.textContent = "Copy didn't work here. Select the address instead.";
    }
    setTimeout(() => (copyStatus.textContent = ""), 3000);
  });
}
