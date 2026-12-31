// Runs before the page is drawn, so a saved theme never flashes the wrong colours.
// The site's content security policy does not allow inline scripts, hence a file.
(() => {
  const device = matchMedia("(prefers-color-scheme: dark)");
  let choice = "auto";
  try {
    choice = localStorage.getItem("theme") || "auto";
  } catch { /* storage is blocked: follow the browser */ }
  if (choice !== "light" && choice !== "dark") choice = "auto";

  const apply = () => {
    document.documentElement.dataset.theme = choice === "auto" ? (device.matches ? "dark" : "light") : choice;
  };
  device.addEventListener("change", apply);
  apply();

  window.siteTheme = {
    get: () => choice,
    set(next) {
      choice = next;
      apply();
      try {
        if (next === "auto") localStorage.removeItem("theme");
        else localStorage.setItem("theme", next);
      } catch { /* storage is blocked: keep it for this visit only */ }
    },
  };
})();
