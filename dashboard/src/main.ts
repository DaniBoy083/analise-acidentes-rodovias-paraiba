import { loadDashboard } from "./application/loadDashboard.js";
import { HttpDashboardRepository } from "./infrastructure/httpDashboardRepository.js";
import {
  renderDashboard,
  renderDashboardError,
} from "./presentation/renderDashboard.js";

function setupNavigation(): void {
  const button =
    document.querySelector<HTMLButtonElement>("[data-menu-button]");

  const navigation =
    document.querySelector<HTMLElement>("[data-navigation]");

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

  navigation.querySelectorAll<HTMLAnchorElement>("a").forEach((link) => {
    link.addEventListener("click", closeMenu);
  });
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

  window.addEventListener("scroll", updateHeader, {
    passive: true,
  });
}

function setupRevealAnimations(): void {
  const elements = document.querySelectorAll<HTMLElement>(".reveal");

  if (elements.length === 0) {
    return;
  }

  const reducedMotion = window.matchMedia(
    "(prefers-reduced-motion: reduce)",
  ).matches;

  if (reducedMotion || !("IntersectionObserver" in window)) {
    elements.forEach((element) => {
      element.classList.add("is-visible");
    });

    return;
  }

  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) {
          return;
        }

        entry.target.classList.add("is-visible");
        observer.unobserve(entry.target);
      });
    },
    {
      threshold: 0.12,
      rootMargin: "0px 0px -40px 0px",
    },
  );

  elements.forEach((element) => {
    observer.observe(element);
  });
}

function setupGithubLink(): void {
  const rawUrl = window.__APP_CONFIG__?.githubUrl;

  const links =
    document.querySelectorAll<HTMLAnchorElement>("[data-github-link]");

  if (links.length === 0) {
    return;
  }

  try {
    const url = rawUrl ? new URL(rawUrl) : null;

    const isSafeGithubUrl =
      url?.protocol === "https:" &&
      url.hostname === "github.com";

    if (!url || !isSafeGithubUrl) {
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

function setupDownloadFeedback(): void {
  const downloadLink = document.querySelector<HTMLAnchorElement>(
    'a[download$=".pbix"]',
  );

  const toast = document.querySelector<HTMLElement>("[data-toast]");

  if (!downloadLink || !toast) {
    return;
  }

  let timeoutId: number | undefined;

  downloadLink.addEventListener("click", () => {
    if (timeoutId !== undefined) {
      window.clearTimeout(timeoutId);
    }

    toast.textContent =
      "Download iniciado. Abra o arquivo no Power BI Desktop.";

    toast.hidden = false;

    timeoutId = window.setTimeout(() => {
      toast.hidden = true;
    }, 4000);
  });
}

async function bootstrap(): Promise<void> {
  setupNavigation();
  setupHeader();
  setupRevealAnimations();
  setupGithubLink();
  setupDownloadFeedback();

  try {
    const repository = new HttpDashboardRepository();
    const dashboard = await loadDashboard(repository);

    renderDashboard(dashboard);
  } catch (error: unknown) {
    const message =
      error instanceof Error
        ? error.message
        : "Erro inesperado ao carregar o painel.";

    renderDashboardError(message);
    console.error("Falha ao inicializar o dashboard:", error);
  }
}

void bootstrap();