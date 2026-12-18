// Portfolio script: sets the footer year and wires up "Copy email".
const yearEl = document.getElementById("year");
if (yearEl) yearEl.textContent = new Date().getFullYear();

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
