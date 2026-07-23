# Nova Trust Bank — Architecture

## 1. Layering (Clean Architecture)

**Backend**

```
config/            Composition root — settings, URL wiring, WSGI/ASGI.
                    Knows about every app; no app should import from config.
apps/<name>/
  models.py         Domain entities + persistence (Django ORM).
  serializers.py     Translation between domain objects and JSON (added per-app from Phase 2 on).
  views.py           Use cases / application layer — orchestrates, contains no business rules itself.
  permissions.py      Authorization rules specific to that app (falls back to apps.core.permissions for shared ones).
  urls.py             That app's slice of the API surface, included into config/urls.py.
```

`apps.core` holds cross-cutting concerns every other app depends on
(shared permissions, the exception handler, health checks) — it never
depends on a feature app. This keeps the dependency graph one-directional:
`config → apps.<feature> → apps.core`, never the reverse.

**Frontend**

```
src/
  app/              Composition root — providers, router. Wires features together.
  features/<name>/  One folder per user-facing capability (landing, auth, dashboard, ...).
                    Each owns its pages/, components/, hooks/, and api calls.
  shared/           Code with no feature opinion: the Axios client, env config,
                    generic UI primitives (Logo, buttons), reusable hooks.
```

A feature may import from `shared/`; `shared/` never imports from a
feature. Features do not import from each other directly — if two
features need the same thing, it belongs in `shared/`.

## 2. Why a custom User model from Phase 1

Django strongly discourages swapping `AUTH_USER_MODEL` after the first
migration — doing so means rewriting migration history. `apps.users.User`
is created now, deliberately minimal (identity fields only), so that
Phase 2 can add authentication state (verification flags, OTP fields,
password-reset tokens) as its own migration without a risky model swap
later.

## 3. API conventions

- Every endpoint lives under `/api/v1/`. A future breaking change ships
  as `/api/v2/` alongside it rather than breaking existing clients.
- Errors always return the same envelope (see `apps.core.exceptions`):
  ```json
  { "error": { "code": "validation_error", "message": "...", "details": { } } }
  ```
- Auth is JWT via `Authorization: Bearer <token>`, issued and refreshed
  under `/api/v1/auth/` (added in Phase 2). Access tokens are short-lived
  (15 min default); refresh tokens rotate and are blacklisted after use.

## 4. Brand system

Nova Trust Bank's visual identity is built to feel like a modern
institution keeping a careful ledger, not a generic fintech app — the
opposite direction of the flat corporate-blue-on-white look most
banking demos default to.

**Color**

| Token | Hex | Use |
|---|---|---|
| `paper` | `#F6F7FB` | App background |
| `ink` | `#0B1526` | Primary text |
| `harbor` | `#16244B` | Primary brand color — navigation, primary text on light, dark surfaces |
| `signal` | `#3D5AFE` | Interactive elements — links, primary CTAs |
| `aurum` | `#C9A15A` | Premium/trust accent, used sparingly (badges, tier marks) — never as a CTA color |
| `growth` | `#1FA97F` | Positive amounts, credits, success states |
| `alert` | `#E24C4B` | Negative amounts, destructive actions, errors |

**Type**

| Role | Typeface | Where |
|---|---|---|
| Display | Fraunces | Headlines, large balance figures — a soft serif that reads as heritage/trust without looking like a template default |
| Body | Inter | UI text, forms, paragraphs |
| Mono | IBM Plex Mono | Account numbers, transaction IDs, timestamps, monetary figures in tables (tabular alignment matters for scanning statements) |

**Signature motif**

A ledger aesthetic — hairline dividers (`border-harbor-100`), numbers
set in tabular monospace, statement-style stat strips — carried from
the landing page through the dashboard and transaction views in later
phases, rather than card-grid-everywhere.

**Motion**

Framer Motion is used for one orchestrated entrance per page (staggered
fade/rise), not scattered micro-animations. `prefers-reduced-motion` is
respected globally via `index.css`.

## 5. Module build order

Phases run sequentially; each phase's routes, models, and API endpoints
build directly on top of the scaffolding in this document. See the root
`README.md` for the current phase checklist.
