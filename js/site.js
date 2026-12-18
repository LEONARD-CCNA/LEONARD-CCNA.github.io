// Small things every page needs: the Nairobi clock, project filters and "Copy email".
(function () {
  "use strict";

  // Local time in Nairobi, so a visitor in another time zone knows when I'll see their email.
  var timeEl = document.getElementById("nairobi-time");
  if (timeEl && window.Intl) {
    var fmt = new Intl.DateTimeFormat("en-GB", { timeZone: "Africa/Nairobi", hour: "2-digit", minute: "2-digit" });
    var tick = function () { timeEl.textContent = fmt.format(new Date()) + " EAT, UTC+3"; };
    tick();
    setInterval(tick, 30000);
  }

  // Project filters
  var filters = document.querySelectorAll(".filter");
  var cards = document.querySelectorAll(".card");
  var earlier = document.querySelectorAll(".earlier-item");
  var earlierBox = document.querySelector(".earlier");
  var empty = document.getElementById("filter-empty");

  function applyFilter(key) {
    var shown = 0;
    filters.forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.filter === key)); });
    cards.forEach(function (c) {
      var on = key === "all" || c.dataset.vlan === key;
      c.hidden = !on;
      if (on) shown++;
    });
    var earlierShown = 0;
    earlier.forEach(function (c) {
      var on = key === "all" || c.dataset.vlan === key;
      c.hidden = !on;
      if (on) earlierShown++;
    });
    if (earlierBox) earlierBox.hidden = earlierShown === 0;
    if (empty) empty.hidden = shown > 0;
  }
  filters.forEach(function (b) {
    b.addEventListener("click", function () { applyFilter(b.dataset.filter); });
  });
  window.portfolioFilter = applyFilter;

  // Copy email
  var copyBtn = document.querySelector(".copy");
  var copyStatus = document.querySelector(".copy-status");
  if (copyBtn && copyStatus) {
    copyBtn.addEventListener("click", function () {
      var done = function (msg) {
        copyStatus.textContent = msg;
        setTimeout(function () { copyStatus.textContent = ""; }, 3500);
      };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(copyBtn.dataset.copy).then(
          function () { done("Email address copied."); },
          function () { done("Copying didn't work here. Select the address above instead."); }
        );
      } else {
        done("Copying didn't work here. Select the address above instead.");
      }
    });
  }
})();
