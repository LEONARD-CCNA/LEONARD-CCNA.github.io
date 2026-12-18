// Portfolio script: loads public repos from the GitHub API and renders them.
const GITHUB_USER = "LEONARD-CCNA";

// Repos to hide from the portfolio (e.g. coursework you don't want to feature).
// CHATBOT, DJANGO and finity are empty repos, hidden until they have code.
const HIDDEN_REPOS = ["LEONARD-CCNA", "LEONARD-CCNA.github.io", "CHATBOT", "DJANGO", "finity"];

const LANG_COLORS = {
  Python: "#3572A5",
  JavaScript: "#f1e05a",
  TypeScript: "#3178c6",
  HTML: "#e34c26",
  CSS: "#563d7c",
  Dart: "#00B4AB",
  Kotlin: "#A97BFF",
  Java: "#b07219",
  "Jupyter Notebook": "#DA5B0B",
  Shell: "#89e051",
};

const reposEl = document.getElementById("repos");
const filtersEl = document.querySelector(".filters");
let allRepos = [];

document.getElementById("year").textContent = new Date().getFullYear();

function prettyName(name) {
  return name.replace(/[-_]+/g, " ").replace(/\s+$/, "").trim();
}

function timeAgo(iso) {
  const days = Math.floor((Date.now() - new Date(iso)) / 86400000);
  if (days < 1) return "today";
  if (days < 30) return `${days}d ago`;
  if (days < 365) return `${Math.floor(days / 30)}mo ago`;
  return `${Math.floor(days / 365)}y ago`;
}

function el(tag, attrs = {}, text) {
  const node = document.createElement(tag);
  Object.entries(attrs).forEach(([k, v]) => node.setAttribute(k, v));
  if (text !== undefined) node.textContent = text;
  return node;
}

function renderRepos(lang) {
  reposEl.innerHTML = "";
  const list = lang === "all" ? allRepos : allRepos.filter((r) => r.language === lang);
  list.forEach((repo) => {
    const card = el("a", { class: "card repo", href: repo.homepage || repo.html_url, target: "_blank", rel: "noopener" });
    card.appendChild(el("h3", {}, prettyName(repo.name)));
    card.appendChild(el("p", {}, repo.description || "Documentation coming soon."));
    const meta = el("div", { class: "meta" });
    if (repo.language) {
      const langSpan = el("span");
      const dot = el("span", { class: "dot" });
      dot.style.background = LANG_COLORS[repo.language] || "var(--accent-2)";
      langSpan.append(dot, repo.language);
      meta.appendChild(langSpan);
    }
    if (repo.stargazers_count) meta.appendChild(el("span", {}, `★ ${repo.stargazers_count}`));
    meta.appendChild(el("span", {}, timeAgo(repo.pushed_at)));
    card.appendChild(meta);
    reposEl.appendChild(card);
  });
}

function renderFilters() {
  const langs = [...new Set(allRepos.map((r) => r.language).filter(Boolean))].sort();
  langs.forEach((lang) => {
    const chip = el("button", { class: "chip", "data-lang": lang }, lang);
    filtersEl.appendChild(chip);
  });
  filtersEl.addEventListener("click", (e) => {
    const btn = e.target.closest(".chip");
    if (!btn) return;
    filtersEl.querySelectorAll(".chip").forEach((c) => c.classList.remove("active"));
    btn.classList.add("active");
    renderRepos(btn.dataset.lang);
  });
}

function showFallback() {
  reposEl.innerHTML = "";
  const msg = el("p", { class: "muted" }, "Couldn't load projects right now. ");
  const link = el("a", { href: `https://github.com/${GITHUB_USER}?tab=repositories`, target: "_blank", rel: "noopener" }, "Browse them on GitHub ↗");
  link.style.color = "var(--accent)";
  msg.appendChild(link);
  reposEl.appendChild(msg);
}

const CACHE_KEY = "gh-repos-cache";
const CACHE_MS = 60 * 60 * 1000; // 1 hour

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
    // Rate-limited or offline: fall back to the snapshot bundled with the site.
    console.warn("GitHub API unavailable, using repos.json snapshot:", err.message);
    const res = await fetch("repos.json");
    if (!res.ok) throw new Error("No snapshot available");
    return res.json();
  }
}

async function loadRepos() {
  try {
    const data = await fetchRepos();
    allRepos = data.filter((r) => !r.fork && !HIDDEN_REPOS.includes(r.name));
    document.getElementById("stat-repos").textContent = allRepos.length;
    renderFilters();
    renderRepos("all");
  } catch (err) {
    console.error(err);
    showFallback();
  }
}

loadRepos();
