import { cp, mkdir, readFile, rm, writeFile } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";

const scriptDirectory = path.dirname(fileURLToPath(import.meta.url));
const dashboardDirectory = path.resolve(scriptDirectory, "..");
const buildDirectory = path.join(dashboardDirectory, ".build");
const distributionDirectory = path.join(dashboardDirectory, "dist");
const assetsDirectory = path.join(distributionDirectory, "assets");

async function readLocalEnvironment() {
  const environmentPath = path.join(dashboardDirectory, ".env.local");

  try {
    const content = await readFile(environmentPath, "utf8");
    return Object.fromEntries(
      content
        .split(/\r?\n/u)
        .map((line) => line.trim())
        .filter((line) => line && !line.startsWith("#") && line.includes("="))
        .map((line) => {
          const separator = line.indexOf("=");
          const key = line.slice(0, separator).trim();
          const rawValue = line.slice(separator + 1).trim();
          const value = rawValue.replace(/^(["'])(.*)\1$/u, "$2");
          return [key, value];
        }),
    );
  } catch (error) {
    if (error && typeof error === "object" && "code" in error && error.code === "ENOENT") {
      return {};
    }
    throw error;
  }
}

function safeJson(value) {
  return JSON.stringify(value).replaceAll("<", "\\u003c");
}

const localEnvironment = await readLocalEnvironment();
const configuration = {
  powerBiEmbedUrl:
    process.env.VITE_POWER_BI_EMBED_URL ?? localEnvironment.VITE_POWER_BI_EMBED_URL ?? "",
  githubUrl: process.env.VITE_GITHUB_URL ?? localEnvironment.VITE_GITHUB_URL ?? "",
};

await rm(distributionDirectory, { recursive: true, force: true });
await mkdir(assetsDirectory, { recursive: true });

await Promise.all([
  cp(path.join(dashboardDirectory, "index.html"), path.join(distributionDirectory, "index.html")),
  cp(path.join(dashboardDirectory, "src", "styles.css"), path.join(assetsDirectory, "styles.css")),
  cp(buildDirectory, assetsDirectory, { recursive: true }),
  cp(path.join(dashboardDirectory, "public", "data"), path.join(distributionDirectory, "data"), {
    recursive: true,
  }),
]);

await writeFile(
  path.join(distributionDirectory, "config.js"),
  `window.__APP_CONFIG__ = ${safeJson(configuration)};\n`,
  "utf8",
);

await rm(buildDirectory, { recursive: true, force: true });
console.log(`Build criado em ${distributionDirectory}`);
