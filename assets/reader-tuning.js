(() => {
  "use strict";

  const button = document.querySelector(".reader-tuning-copy");
  const text = document.getElementById("reader-protocol-text");
  const details = document.getElementById("reader-protocol");
  const status = document.querySelector(".reader-tuning-status");
  if (!button || !text || !details || !status) return;

  button.hidden = false;
  button.addEventListener("click", async () => {
    status.textContent = "";
    try {
      await navigator.clipboard.writeText(text.textContent.trim());
      status.textContent = "Protocol copied.";
    } catch {
      // Leave a visible, selected copy if clipboard access is unavailable.
      details.open = true;
      text.focus();
      const range = document.createRange();
      range.selectNodeContents(text);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      status.textContent = "Text selected. Copy to continue.";
    }
  });
})();
