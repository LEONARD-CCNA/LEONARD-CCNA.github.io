// The network map and the terminal on the home page. Both read the same data, built from
// tools/content.py, and both work with the keyboard. The map is plain SVG links without this script.
(function () {
  "use strict";

  var dataEl = document.getElementById("console-data");
  if (!dataEl) return;
  var DATA = JSON.parse(dataEl.textContent);
  var HOSTS = DATA.hosts;
  var VLANS = DATA.vlans;
  var byHost = {};
  HOSTS.forEach(function (h) { byHost[h.host] = h; });
  var vlanById = {};
  VLANS.forEach(function (v) { vlanById[v.id] = v; });
  var reduceMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function el(tag, attrs, children) {
    var n = document.createElement(tag);
    if (attrs) Object.keys(attrs).forEach(function (k) {
      if (k === "text") n.textContent = attrs[k];
      else if (k === "class") n.className = attrs[k];
      else n.setAttribute(k, attrs[k]);
    });
    (children || []).forEach(function (c) { n.appendChild(typeof c === "string" ? document.createTextNode(c) : c); });
    return n;
  }

  // ------------------------------------------------------------ map
  var svg = document.getElementById("topology");
  var info = document.getElementById("map-info");
  var legendHTML = info ? info.innerHTML : "";
  var SVGNS = "http://www.w3.org/2000/svg";
  var packetLayer = svg ? svg.querySelector(".packets") : null;
  var mapVisible = false;

  function hostEl(name) { return svg ? svg.querySelector('.host[data-host="' + name + '"]') : null; }
  function switchEl(vlan) { return svg ? svg.querySelector('.switch[data-vlan="' + vlan + '"]') : null; }

  function showInfo(h) {
    if (!info) return;
    var v = vlanById[h.vlan];
    info.innerHTML = "";
    info.appendChild(el("span", { class: "info-host", text: h.host }));
    if (h.name.toLowerCase() !== h.host) info.appendChild(el("strong", { text: h.name }));
    info.appendChild(el("span", { text: "VLAN " + v.id + ", " + v.name }));
    info.appendChild(el("span", { class: "info-desc", text: h.oneliner + (h.featured ? " " + h.proof + "." : "") }));
  }
  function clearInfo() {
    if (info) info.innerHTML = legendHTML;
    if (svg) svg.querySelectorAll(".is-active").forEach(function (n) { n.classList.remove("is-active"); });
  }
  function activate(name) {
    var h = byHost[name];
    if (!h) return;
    clearInfo();
    var he = hostEl(name), se = switchEl(h.vlan);
    if (he) he.classList.add("is-active");
    if (se) se.classList.add("is-active");
    showInfo(h);
  }

  if (svg) {
    svg.querySelectorAll(".host").forEach(function (a) {
      var name = a.getAttribute("data-host");
      a.addEventListener("mouseenter", function () { activate(name); });
      a.addEventListener("focus", function () { activate(name); });
      a.addEventListener("mouseleave", clearInfo);
      a.addEventListener("blur", clearInfo);
    });
  }

  // The route a packet takes: core router, down to the VLAN's switch, along its bus, to the host.
  function route(name) {
    var he = hostEl(name);
    if (!he) return null;
    var h = byHost[name];
    var sw = switchEl(h.vlan).querySelector("rect");
    var led = he.querySelector(".host-led");
    var core = svg.querySelector(".core rect");
    var cx = +core.getAttribute("x") + +core.getAttribute("width") / 2;
    var cy = +core.getAttribute("y") + +core.getAttribute("height");
    var sx = +sw.getAttribute("x") + +sw.getAttribute("width") / 2;
    var sy = +sw.getAttribute("y");
    var sb = sy + +sw.getAttribute("height");
    var lx = +led.getAttribute("cx"), ly = +led.getAttribute("cy");
    var bx = lx - 6;
    return [[cx, cy], [sx, sy], [bx, sb], [bx, ly], [lx, ly]];
  }

  function travel(points, cls, done) {
    if (!packetLayer || reduceMotion) { if (done) done(); return; }
    var segs = [], total = 0;
    for (var i = 1; i < points.length; i++) {
      var dx = points[i][0] - points[i - 1][0], dy = points[i][1] - points[i - 1][1];
      var len = Math.sqrt(dx * dx + dy * dy);
      segs.push(len);
      total += len;
    }
    var dot = document.createElementNS(SVGNS, "circle");
    dot.setAttribute("r", "4");
    dot.setAttribute("class", "packet " + (cls || ""));
    packetLayer.appendChild(dot);
    var duration = Math.max(600, total / 0.32);
    var start = null;
    function frame(t) {
      if (start === null) start = t;
      var d = Math.min(1, (t - start) / duration) * total;
      var acc = 0, k = 0;
      while (k < segs.length - 1 && acc + segs[k] < d) { acc += segs[k]; k++; }
      var f = segs[k] ? (d - acc) / segs[k] : 1;
      var x = points[k][0] + (points[k + 1][0] - points[k][0]) * f;
      var y = points[k][1] + (points[k + 1][1] - points[k][1]) * f;
      dot.setAttribute("cx", x.toFixed(1));
      dot.setAttribute("cy", y.toFixed(1));
      if (d < total) requestAnimationFrame(frame);
      else { dot.remove(); if (done) done(); }
    }
    requestAnimationFrame(frame);
  }

  function ping(name, done) {
    var r = route(name);
    if (!r) { if (done) done(); return; }
    var he = hostEl(name);
    travel(r, "", function () {
      if (he) he.classList.add("is-pinged");
      travel(r.slice().reverse(), "packet-reply", function () {
        setTimeout(function () { if (he) he.classList.remove("is-pinged"); }, 400);
        if (done) done();
      });
    });
  }

  // Quiet background traffic while the map is on screen.
  if (svg && !reduceMotion && "IntersectionObserver" in window) {
    new IntersectionObserver(function (entries) {
      mapVisible = entries[0].isIntersecting;
    }).observe(svg);
    setInterval(function () {
      if (!mapVisible || document.hidden || getComputedStyle(svg).display === "none") return;
      var h = HOSTS[Math.floor(Math.random() * HOSTS.length)];
      travel(route(h.host) || [], "");
    }, 1800);
  }

  // ------------------------------------------------------------ terminal
  var out = document.getElementById("term-output");
  var form = document.getElementById("term-form");
  var input = document.getElementById("term-input");
  if (!out || !form || !input) return;

  var history = [];
  var histPos = 0;

  function print(node) {
    out.appendChild(node);
    out.scrollTop = out.scrollHeight;
  }
  function line(text, cls) { print(el("p", { class: cls || "", text: text })); }
  function pre(text) { print(el("pre", { text: text })); }
  function link(text, href) {
    var a = el("a", { href: href, text: text });
    if (/^https?:/.test(href) && href.indexOf(location.host) === -1) { a.target = "_blank"; a.rel = "noopener"; }
    return a;
  }
  function pad(s, n) { s = String(s); while (s.length < n) s += " "; return s; }

  function findHost(arg) {
    if (!arg) return null;
    var q = arg.toLowerCase();
    if (byHost[q]) return byHost[q];
    for (var i = 0; i < HOSTS.length; i++) {
      var h = HOSTS[i];
      if (h.slug === q || h.name.toLowerCase() === q) return h;
    }
    var starts = HOSTS.filter(function (h) { return h.host.indexOf(q) === 0; });
    return starts.length === 1 ? starts[0] : null;
  }
  function needHost(cmd, arg) {
    var h = findHost(arg);
    if (!h) {
      line(arg ? cmd + ": unknown host '" + arg + "'. Type ls to see the hosts." : "Usage: " + cmd + " <host>, for example " + cmd + " snapback", "warn");
    }
    return h;
  }

  var COMMANDS = {
    help: { about: "list the commands", run: function () {
      var rows = Object.keys(COMMANDS).filter(function (k) { return !COMMANDS[k].hidden; }).map(function (k) {
        return pad(k + (COMMANDS[k].arg ? " " + COMMANDS[k].arg : ""), 22) + COMMANDS[k].about;
      });
      pre(rows.join("\n"));
      line("Tab completes commands and host names. Up and down arrows go through earlier commands.", "dim");
    } },
    whoami: { about: "who runs this network", run: function () {
      var p = DATA.person;
      pre("Leonard Kiprotich\n" + p.status + "\n" + p.graduating + "\nNairobi, Kenya");
    } },
    ls: { about: "list every host", run: function () {
      pre(HOSTS.map(function (h) { return h.host; }).join("  "));
    } },
    projects: { about: "projects by VLAN, with links", run: function () {
      VLANS.forEach(function (v) {
        line("VLAN " + v.id + "  " + v.name, "dim");
        var ul = el("ul");
        HOSTS.filter(function (h) { return h.vlan === v.id; }).forEach(function (h) {
          ul.appendChild(el("li", null, ["  ", link(h.host, h.url), "  " + h.title]));
        });
        print(ul);
      });
    } },
    "show vlan brief": { about: "the VLANs and their hosts, IOS style", run: function () {
      var rows = [pad("VLAN", 6) + pad("Name", 14) + pad("Status", 9) + "Hosts", pad("----", 6) + pad("----", 14) + pad("------", 9) + "-----"];
      VLANS.forEach(function (v) {
        var hs = HOSTS.filter(function (h) { return h.vlan === v.id; }).map(function (h) { return h.host; });
        rows.push(pad(v.id, 6) + pad(v.name.toLowerCase().replace(/ /g, "-"), 14) + pad("active", 9) + hs.join(", "));
      });
      pre(rows.join("\n"));
    } },
    cat: { arg: "<host>", about: "what a project is", run: function (arg) {
      var h = needHost("cat", arg);
      if (!h) return;
      var v = vlanById[h.vlan];
      pre(h.name + ": " + h.title + "\n" + h.kind + ", " + h.year + ". VLAN " + v.id + ", " + v.name + ".\n\n" + h.oneliner + "\n\nBuilt with " + h.stack.join(", ") + ". " + h.proof + ".");
      print(el("p", null, [link(h.featured ? "Read the write-up" : "Open it", h.url), "   ", link("Code on GitHub", h.code)]));
      activate(h.host);
    } },
    ping: { arg: "<host>", about: "send a packet across the map", run: function (arg) {
      var h = needHost("ping", arg);
      if (!h) return;
      line("PING " + h.host + " (VLAN " + h.vlan + ")", "dim");
      activate(h.host);
      ping(h.host, function () {
        line("Reply from " + h.host + ": host is up. " + (h.ci ? h.proof + "." : h.kind + "."), "ok");
      });
    } },
    traceroute: { arg: "<host>", about: "the path to a project", run: function (arg) {
      var h = needHost("traceroute", arg);
      if (!h) return;
      var v = vlanById[h.vlan];
      pre("traceroute to " + h.host + "\n 1  leokip-core\n 2  vlan" + v.id + "-switch (" + v.name + ")\n 3  " + h.host);
      activate(h.host);
      travel(route(h.host) || [], "");
    } },
    open: { arg: "<host>", about: "open a project", run: function (arg) {
      var h = needHost("open", arg);
      if (!h) return;
      line("Opening " + h.name + "...", "dim");
      if (/^https?:/.test(h.url)) window.open(h.url, "_blank", "noopener");
      else setTimeout(function () { location.href = h.url; }, 300);
    } },
    skills: { about: "what I work with", run: function () {
      DATA.skills.forEach(function (g) { line(g[0], "dim"); pre("  " + g[1].join("\n  ")); });
    } },
    education: { about: "where I studied", run: function () {
      pre(DATA.education.map(function (e) { return pad(e[0], 14) + e[1] + "\n" + pad("", 14) + e[2]; }).join("\n"));
    } },
    certs: { about: "certificates, with links to verify them", run: function () {
      var ul = el("ul");
      DATA.certs.forEach(function (c) { ul.appendChild(el("li", null, [link(c.name, c.url), "  " + c.issuer + ", " + c.date])); });
      print(ul);
    } },
    "show cdp neighbors": { about: "where else to find me", run: function () {
      pre(pad("Device ID", 12) + pad("Interface", 12) + "Address\n" + pad("email", 12) + pad("smtp", 12) + DATA.email + "\n" + pad("github", 12) + pad("https", 12) + "github.com/LEONARD-CCNA\n" + pad("linkedin", 12) + pad("https", 12) + "linkedin.com/in/leonardkiprotich-87664a352");
    } },
    contact: { about: "how to reach me", run: function () {
      print(el("p", null, ["Email: ", link(DATA.email, "mailto:" + DATA.email)]));
      print(el("p", null, ["GitHub: ", link("github.com/LEONARD-CCNA", DATA.github)]));
      print(el("p", null, ["LinkedIn: ", link("leonardkiprotich", DATA.linkedin)]));
      line("Type email to copy my address.", "dim");
    } },
    email: { about: "copy my email address", run: function () {
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(DATA.email).then(function () { line("Copied " + DATA.email, "ok"); }, function () { line(DATA.email); });
      } else line(DATA.email);
    } },
    history: { about: "commands you've typed", run: function () {
      pre(history.map(function (c, i) { return pad(i + 1, 4) + c; }).join("\n") || "(none yet)");
    } },
    clear: { about: "clear the screen", run: function () { out.innerHTML = ""; } },
    sudo: { hidden: true, run: function () { line("leonard is not in the sudoers file. This incident will be reported.", "warn"); } },
    exit: { hidden: true, run: function () { line("You can close the tab any time. Or type contact to get in touch.", "dim"); } },
  };
  var ALIASES = { "?": "help", "show vlan": "show vlan brief", "ls -la": "ls", "ls -l": "ls", dir: "ls", cls: "clear", "show cdp neighbours": "show cdp neighbors", man: "help" };

  function run(raw) {
    var cmd = raw.trim().replace(/\s+/g, " ");
    if (!cmd) return;
    print(el("p", { class: "echo", text: cmd }));
    history.push(cmd);
    histPos = history.length;
    var lower = cmd.toLowerCase();
    if (ALIASES[lower]) lower = ALIASES[lower];
    if (COMMANDS[lower]) { COMMANDS[lower].run(""); return; }
    var sp = lower.indexOf(" ");
    var name = sp === -1 ? lower : lower.slice(0, sp);
    var arg = sp === -1 ? "" : cmd.slice(sp + 1).trim();
    if (ALIASES[name]) name = ALIASES[name];
    if (name === "cd") { var h = findHost(arg); if (h) { COMMANDS.open.run(arg); return; } }
    if (COMMANDS[name]) { COMMANDS[name].run(arg); return; }
    line(name + ": command not found. Type help to see what works here.", "warn");
  }

  form.addEventListener("submit", function (ev) {
    ev.preventDefault();
    run(input.value);
    input.value = "";
  });

  input.addEventListener("keydown", function (ev) {
    if (ev.key === "ArrowUp" && history.length) {
      histPos = Math.max(0, histPos - 1);
      input.value = history[histPos];
      ev.preventDefault();
    } else if (ev.key === "ArrowDown" && history.length) {
      histPos = Math.min(history.length, histPos + 1);
      input.value = history[histPos] || "";
      ev.preventDefault();
    } else if (ev.key === "Tab" && input.value.trim()) {
      var v = input.value.replace(/^\s+/, "");
      var sp = v.lastIndexOf(" ");
      var pool, prefix, head;
      if (sp === -1) { pool = Object.keys(COMMANDS).filter(function (k) { return !COMMANDS[k].hidden; }); prefix = v; head = ""; }
      else { pool = HOSTS.map(function (h) { return h.host; }); prefix = v.slice(sp + 1); head = v.slice(0, sp + 1); }
      var hits = pool.filter(function (p) { return p.indexOf(prefix.toLowerCase()) === 0; });
      if (hits.length === 1) { input.value = head + hits[0] + (sp === -1 && COMMANDS[hits[0]].arg ? " " : ""); ev.preventDefault(); }
      else if (hits.length > 1) { line(hits.join("  "), "dim"); ev.preventDefault(); }
    }
  });

  // Start with a short introduction, so the screen isn't empty.
  run("whoami");
  history = []; histPos = 0;

  document.querySelectorAll(".term-chips button").forEach(function (b) {
    b.addEventListener("click", function () { run(b.getAttribute("data-cmd")); });
  });
})();
