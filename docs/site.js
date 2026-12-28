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

const hero = document.querySelector(".hero");
function fitHeroToViewport() {
  const headerSpace = hero.getBoundingClientRect().top + window.scrollY;
  hero.style.setProperty("--header-space", `${headerSpace}px`);
}
fitHeroToViewport();
new ResizeObserver(fitHeroToViewport).observe(navigation);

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
    menuButton.focus({ preventScroll: true });
  }
});

const languagePicker = document.querySelector(".language-picker");
const languageToggle = languagePicker.querySelector("summary");

languagePicker.addEventListener("keydown", (event) => {
  if (event.key === "Escape" && languagePicker.open) {
    languagePicker.open = false;
    languageToggle.focus();
  }
});

document.addEventListener("click", (event) => {
  if (languagePicker.open && !languagePicker.contains(event.target)) {
    languagePicker.open = false;
  }
});

const copyMessages = {
  en: {
    success: "Commands copied.",
    failure: "Clipboard unavailable. Copy the commands manually."
  },
  es: {
    success: "Comandos copiados.",
    failure: "No se pudo acceder al portapapeles. Copia los comandos manualmente."
  },
  "zh-Hans": {
    success: "命令已复制。",
    failure: "无法访问剪贴板，请手动复制命令。"
  }
};
const copyMessage = copyMessages[document.documentElement.lang] ?? copyMessages.en;

const setupTabList = document.querySelector(".setup-tabs");
const setupTabs = Array.from(setupTabList.querySelectorAll('[role="tab"]'));

function selectSetupTab(selected) {
  for (const tab of setupTabs) {
    const active = tab === selected;
    tab.setAttribute("aria-selected", String(active));
    tab.tabIndex = active ? 0 : -1;
    document.getElementById(tab.getAttribute("aria-controls")).hidden = !active;
  }
}

setupTabs.forEach((tab, index) => {
  tab.addEventListener("click", () => selectSetupTab(tab));
  tab.addEventListener("keydown", (event) => {
    const last = setupTabs.length - 1;
    let next;
    switch (event.key) {
      case "ArrowLeft": next = index === 0 ? last : index - 1; break;
      case "ArrowRight": next = index === last ? 0 : index + 1; break;
      case "Home": next = 0; break;
      case "End": next = last; break;
      default: return;
    }
    event.preventDefault();
    selectSetupTab(setupTabs[next]);
    setupTabs[next].focus();
  });
});
selectSetupTab(setupTabs[0]);
setupTabList.hidden = false;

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
      status.textContent = copyMessage.success;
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
      status.textContent = copyMessage.failure;
    } finally {
      button.removeAttribute("aria-disabled");
    }
  });
}
