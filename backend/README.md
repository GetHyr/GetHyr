Local development

- Copy .env.example to .env and fill keys
- docker compose up --build

API headers

- Authorization: Bearer <JWT>
- X-Org-Id: <organization id>

Extension ingest

- POST /api/extension/ingest with header X-Extension-Api-Key