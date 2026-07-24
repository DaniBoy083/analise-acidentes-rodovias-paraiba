import { copyFile, mkdir } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";

const scriptDirectory = path.dirname(fileURLToPath(import.meta.url));
const dashboardDirectory = path.resolve(scriptDirectory, "..");
const projectDirectory = path.resolve(dashboardDirectory, "..");
const sourceDirectory = path.join(projectDirectory, "data", "dashboard");
const targetDirectory = path.join(dashboardDirectory, "public", "data");

const requiredFiles = ["indicadores_gerais.json", "evolucao_mensal.csv", "rodovias.csv"];

await mkdir(targetDirectory, { recursive: true });

await Promise.all(
  requiredFiles.map(async (fileName) => {
    const sourcePath = path.join(sourceDirectory, fileName);
    const targetPath = path.join(targetDirectory, fileName);
    await copyFile(sourcePath, targetPath);
  }),
);

console.log(`Dados sincronizados em ${targetDirectory}`);
