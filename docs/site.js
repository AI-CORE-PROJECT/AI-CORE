const navigation = document.querySelector("nav");
const menuButton = navigation.querySelector(".menu-toggle");
const menuLinks = navigation.querySelector(".nav-links");
const mobile = window.matchMedia("(max-width: 740px)");

function setMenu(open) {
  menuButton.setAttribute("aria-expanded", String(open));
}

function syncNavigation() {
  const focusInMenu = menuLinks.contains(document.activeElement);
  const focusOnButton = document.activeElement === menuButton;
  menuButton.hidden = !mobile.matches;
  setMenu(false);
  if (mobile.matches && focusInMenu) menuButton.focus();
  if (!mobile.matches && focusOnButton) menuLinks.querySelector("a").focus();
}

navigation.classList.add("nav-ready");
syncNavigation();
mobile.addEventListener("change", syncNavigation);

menuButton.addEventListener("click", () => {
  setMenu(menuButton.getAttribute("aria-expanded") !== "true");
});

navigation.addEventListener("keydown", (event) => {
  if (event.key === "Escape" && menuButton.getAttribute("aria-expanded") === "true") {
    setMenu(false);
    menuButton.focus();
  }
});

menuLinks.addEventListener("click", (event) => {
  const link = event.target.closest("a");
  if (link && mobile.matches && !event.ctrlKey && !event.metaKey && !event.shiftKey && !event.altKey) {
    setMenu(false);
    document.querySelector(link.hash)?.focus({ preventScroll: true });
  }
});

const osPicker = document.querySelector(".os-picker");
const platforms = document.querySelectorAll("[data-platform]");

function showPlatform(platform) {
  for (const panel of platforms) {
    panel.hidden = panel.dataset.platform !== platform;
  }
}

showPlatform(osPicker.querySelector(":checked").value);
osPicker.hidden = false;
osPicker.addEventListener("change", (event) => showPlatform(event.target.value));

for (const button of document.querySelectorAll("[data-copy]")) {
  const code = document.getElementById(button.dataset.copy);
  const status = button.closest(".command-block").querySelector(".copy-status");
  let reset;
  button.hidden = false;

  button.addEventListener("click", async () => {
    if (button.hasAttribute("aria-disabled")) return;
    clearTimeout(reset);
    button.setAttribute("aria-disabled", "true");
    status.textContent = "";
    try {
      await navigator.clipboard.writeText(code.textContent.trim());
      button.classList.add("is-copied");
      status.textContent = "Commands copied.";
      reset = setTimeout(() => {
        button.classList.remove("is-copied");
        status.textContent = "";
      }, 2500);
    } catch {
      button.classList.remove("is-copied");
      const selection = window.getSelection();
      if (selection) {
        const range = document.createRange();
        range.selectNodeContents(code);
        selection.removeAllRanges();
        selection.addRange(range);
      }
      status.textContent = "Clipboard unavailable. Copy the commands manually.";
    } finally {
      button.removeAttribute("aria-disabled");
    }
  });
}
