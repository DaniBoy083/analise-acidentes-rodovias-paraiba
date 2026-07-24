import { loadDashboard } from "./application/loadDashboard.js";
import { HttpDashboardRepository } from "./infrastructure/httpDashboardRepository.js";
import { renderDashboard, renderDashboardError } from "./presentation/renderDashboard.js";

function setupNavigation(): void {
  const button = document.querySelector<HTMLButtonElement>("[data-menu-button]");
  const navigation = document.querySelector<HTMLElement>("[data-navigation]");

  if (!button || !navigation) {
    return;
  }

  const closeMenu = (): void => {
    button.setAttribute("aria-expanded", "false");
    navigation.classList.remove("is-open");
  };

  button.addEventListener("click", () => {
    const expanded = button.getAttribute("aria-expanded") === "true";
    button.setAttribute("aria-expanded", String(!expanded));
    navigation.classList.toggle("is-open", !expanded);
  });

  navigation.querySelectorAll("a").forEach((link) => link.addEventListener("click", closeMenu));
}

function setupHeader(): void {
  const header = document.querySelector<HTMLElement>("[data-header]");
  if (!header) {
    return;
  }

  const updateHeader = (): void => {
    header.classList.toggle("is-scrolled", window.scrollY > 24);
  };

  updateHeader();
  window.addEventListener("scroll", updateHeader, { passive: true });
}

function setupRevealAnimations(): void {
  const elements = document.querySelectorAll<HTMLElement>(".reveal");

  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    elements.forEach((element) => element.classList.add("is-visible"));
    return;
  }

  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.12 },
  );

  elements.forEach((element) => observer.observe(element));
}

function getSafePowerBiUrl(rawUrl: string | undefined): URL | null {
  if (!rawUrl) {
    return null;
  }

  try {
    const url = new URL(rawUrl);
    const allowedHosts = new Set(["app.powerbi.com", "app.fabric.microsoft.com"]);
    return url.protocol === "https:" && allowedHosts.has(url.hostname) ? url : null;
  } catch {
    return null;
  }
}

function setupPowerBiEmbed(): void {
  const frame = document.querySelector<HTMLIFrameElement>("[data-power-bi-frame]");
  const placeholder = document.querySelector<HTMLElement>("[data-power-bi-placeholder]");
  const link = document.querySelector<HTMLAnchorElement>("[data-power-bi-link]");
  const url = getSafePowerBiUrl(window.__APP_CONFIG__?.powerBiEmbedUrl);

  if (!frame || !placeholder || !link || !url) {
    link?.addEventListener("click", (event) => {
      event.preventDefault();
      placeholder?.scrollIntoView({ behavior: "smooth", block: "center" });
    });
    return;
  }

  frame.src = url.toString();
  frame.hidden = false;
  placeholder.hidden = true;
  link.href = url.toString();
  link.target = "_blank";
  link.rel = "noopener noreferrer";
}

function setupGithubLink(): void {
  const rawUrl = window.__APP_CONFIG__?.githubUrl;
  const links = document.querySelectorAll<HTMLAnchorElement>("[data-github-link]");

  try {
    const url = rawUrl ? new URL(rawUrl) : null;
    if (!url || url.protocol !== "https:" || url.hostname !== "github.com") {
      links.forEach((link) => {
        link.hidden = true;
      });
      return;
    }

    links.forEach((link) => {
      link.href = url.toString();
      link.target = "_blank";
      link.rel = "noopener noreferrer";
    });
  } catch {
    links.forEach((link) => {
      link.hidden = true;
    });
  }
}

async function bootstrap(): Promise<void> {
  setupNavigation();
  setupHeader();
  setupRevealAnimations();
  setupPowerBiEmbed();
  setupGithubLink();

  try {
    const repository = new HttpDashboardRepository();
    const dashboard = await loadDashboard(repository);
    renderDashboard(dashboard);
  } catch (error) {
    const message = error instanceof Error ? error.message : "Erro inesperado ao carregar o painel.";
    renderDashboardError(message);
    console.error(error);
  }
}

void bootstrap();
