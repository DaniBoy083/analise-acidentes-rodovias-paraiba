# Front-end do projeto

Landing page desenvolvida com **TypeScript puro**, HTML semântico e CSS
responsivo. Não há framework de interface nem dependências de execução. A
identidade usa preto, vermelho e branco, inspirados nas cores da bandeira da
Paraíba.

## Desenvolvimento local

```bash
cd dashboard
npm install
npm run dev
```

O site será servido em `http://localhost:4173`.

O script de build:

1. sincroniza os indicadores de `data/dashboard`;
2. valida e compila o TypeScript;
3. copia HTML, CSS e dados para `dashboard/dist`;
4. gera `config.js` com as variáveis públicas do front-end.

## Build

```bash
npm run build
```

O resultado será criado em `dashboard/dist`.

## Incorporar o Power BI

1. Copie `.env.example` para `.env.local`;
2. Defina `VITE_POWER_BI_EMBED_URL` com a URL pública segura do relatório;
3. Execute um novo build.

```powershell
Copy-Item .env.example .env.local
npm run build
```

O código aceita apenas URLs HTTPS dos domínios `app.powerbi.com` e
`app.fabric.microsoft.com`.

> Atenção: "Publicar na Web" deixa o relatório acessível publicamente. Não use
> esse recurso com informações pessoais, confidenciais ou restritas.

## Organização

```text
src/
├── domain/          # tipos e contratos
├── application/     # caso de uso de carregamento
├── infrastructure/  # acesso aos arquivos CSV e JSON
├── presentation/    # renderização, gráficos SVG e interface
├── global.d.ts
├── main.ts
└── styles.css
```
