// ClaimClear: show the "Security issue found" message as a red alert (Chainlit's Markdown has no colours).
(function () {
  const TITLE = "Security issue found";
  function mark() {
    document.querySelectorAll(".message-content:not(.cc-alert)").forEach(function (box) {
      const title = Array.from(box.querySelectorAll(".font-bold, strong"))
        .find(function (e) { return e.textContent.includes(TITLE); });
      if (title) {
        box.classList.add("cc-alert");
        title.classList.add("cc-alert-title");
      }
    });
  }
  new MutationObserver(mark).observe(document.documentElement, { childList: true, subtree: true });
  mark();
})();
