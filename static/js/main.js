document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("topic-form");
  const button = document.getElementById("generate-btn");
  if (form && button) {
    form.addEventListener("submit", () => {
      button.disabled = true;
      button.textContent = "Building your roadmap...";
    });
  }

  const roadmap = document.getElementById("roadmap-content");
  if (roadmap && window.marked) {
    roadmap.innerHTML = marked.parse(roadmap.dataset.markdown || "");
  }

  const copyButton = document.getElementById("copy-btn");
  if (copyButton && roadmap) {
    copyButton.addEventListener("click", async () => {
      const text = roadmap.innerText;
      try {
        await navigator.clipboard.writeText(text);
        copyButton.textContent = "Copied!";
        setTimeout(() => copyButton.textContent = "Copy roadmap", 1600);
      } catch {
        copyButton.textContent = "Copy unavailable";
      }
    });
  }
});
