# JUMP Bank frontend

React and TypeScript frontend for the JUMP Bank FastAPI service. The UI covers
the customer, account, and transaction endpoints exposed by the backend.

## Development

Start FastAPI from the repository root:

```powershell
python -m uvicorn app.main:app --reload
```

In another terminal, start the frontend:

```powershell
cd frontend
npm install
npm run dev
```

Vite forwards browser requests under `/api` to FastAPI at
`http://127.0.0.1:8000`, so local development does not require cross-origin
requests.

## API types

With FastAPI running, regenerate the TypeScript API contract after changing
routes or Pydantic models:

```powershell
npm run generate:api
```

`src/api/schema.d.ts` is generated from FastAPI's `/openapi.json` and should not
be edited manually.

## Tooling

- Vite runs and builds the frontend.
- `openapi-typescript` generates the API contract.
- `openapi-fetch` makes type-checked HTTP requests.
- React's built-in state and effects manage the customer screen.

<!-- Vite starter notes retained below for reference. -->

This template provides a minimal setup to get React working in Vite with HMR and some Oxlint rules.

Currently, two official plugins are available:

- [@vitejs/plugin-react](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react) uses [Oxc](https://oxc.rs)
- [@vitejs/plugin-react-swc](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react-swc) uses [SWC](https://swc.rs/)

## React Compiler

The React Compiler is not enabled on this template because of its impact on dev & build performances. To add it, see [this documentation](https://react.dev/learn/react-compiler/installation).

## Expanding the Oxlint configuration

If you are developing a production application, we recommend enabling type-aware lint rules by installing `oxlint-tsgolint` and editing `.oxlintrc.json`:

```json
{
  "$schema": "./node_modules/oxlint/configuration_schema.json",
  "plugins": ["react", "typescript", "oxc"],
  "options": {
    "typeAware": true
  },
  "rules": {
    "react/rules-of-hooks": "error",
    "react/only-export-components": ["warn", { "allowConstantExport": true }]
  }
}
```

See the [Oxlint rules documentation](https://oxc.rs/docs/guide/usage/linter/rules) for the full list of rules and categories.
