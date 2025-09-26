# Traffic History Dashboard – Design Document

## 1. Objectives & Scope
- Enable commuters to track historical traffic trends for configured routes and surface the optimal departure time for the current moment.
- Deliver a Vercel-hosted Next.js application with a database-backed backend and cron-driven ingestion pipeline.
- Ensure the system can switch between Postgres (production) and SQLite (local dev) without code changes.
- Maintain a clean separation between data collection (cron) and user interface (dashboard/admin) layers.

## 2. Non-Goals
- Real-time streaming updates faster than the five-minute cron cadence.
- Support for arbitrary transportation modes beyond driving (car) initially.
- Advanced analytics such as predictive modeling beyond historical averages.

## 3. High-Level Architecture
```
Vercel Cron ──HTTP──▶ /api/cron/ingest ──┐
                                      │
                        Traffic Service │
                                      ▼
                                  Repository ──▶ Database (Postgres | SQLite)
                                      ▲
                                      │
Next.js App Router ──▶ /api/routes/* ──┘
                    └─▶ /app/... pages (dashboard + admin)
```
- **Cron ingestion** runs as a Vercel serverless function triggered every five minutes. It fetches active routes, calls the traffic service, writes samples, and purges data older than 30 days.
- **API routes** expose CRUD for routes (admin) and read-only history/summaries (dashboard). They load the same repository abstraction used by cron.
- **UI** is a Next.js App Router project. Server components perform initial data fetches; client components refresh key tiles via polling hooks.

## 4. Module Breakdown
- `db/traffic-repository.ts` – Defines `TrafficRepository` interface and exports `createRepository` factory that returns `PostgresTrafficRepository` or `SqliteTrafficRepository` based on env vars. The constructor ensures schema creation and optional seed data for dev.
- `services/google-traffic.ts` – Implements `TrafficService` with methods `resolveRouteConfig`, `fetchSample`, `fetchBatch`. Wraps `@googlemaps/google-maps-services-js` with retry/backoff, exponential jitter, and rate limiting.
- `routes/api/cron/ingest.ts` – Cron handler: loads repo/service, filters active routes, collects samples, records metrics, purges old data. Hardened via secret header check.
- `routes/api/routes/*` – REST handlers for admin CRUD, history retrieval, and summary endpoint (`/best-departure`). Validated with Zod schemas.
- `app/` – Next.js pages: landing (`/`), route detail (`/routes/[id]`), admin dashboard (`/admin/routes`). Shared UI components in `components/`.

## 5. Data Model
### 5.1 Tables
- **`routes`**
  - `id UUID PK`
  - `name TEXT`
  - `origin_text TEXT`
  - `origin_lat DOUBLE`
  - `origin_lng DOUBLE`
  - `destination_text TEXT`
  - `destination_lat DOUBLE`
  - `destination_lng DOUBLE`
  - `arrival_time_local TIME`
  - `timezone TEXT` (IANA name)
  - `active_days_mask SMALLINT` (bitmask for week days)
  - `traffic_free_seconds INTEGER`
  - `polling_window_start INTEGER` (seconds before arrival)
  - `polling_window_end INTEGER`
  - `created_at TIMESTAMP`
  - `updated_at TIMESTAMP`

- **`route_samples`**
  - `id UUID PK`
  - `route_id UUID FK routes`
  - `collected_at TIMESTAMP`
  - `duration_without_traffic INTEGER`
  - `duration_with_traffic INTEGER`
  - `traffic_delay_seconds INTEGER`
  - `traffic_model TEXT`
  - `status TEXT` (OK | FAILED_API | FAILED_QUOTA, etc.)
  - `meta_payload JSONB`

- **`route_event_log`** (optional, later)
  - Audit trail for admin actions; not required initially.

### 5.2 Seed Data & Initialization
- First run on SQLite seeds `routes` with a sample commute for local testing.
- Repositories migrate schema on init using versioned SQL scripts stored under `migrations/`.

## 6. Traffic Service Design
- Uses Google Maps Distance Matrix API.
- `resolveRouteConfig` (called on route creation/update) geocodes origin/destination, derives traffic-free duration (leaves at off-peak: 3 AM local or `traffic_model=optimistic`).
- `fetchSample(route, nowUtc)` returns durations, computed delay, and raw API payload for debugging.
- Batched requests respect rate limits (QPS 10). Implementation groups requests by origin to reuse distance matrix batching.
- Handles errors: retries idempotent 429/5xx, records `FAILED_*` status without crashing cron.

## 7. Scheduling Logic
- Stored `arrival_time_local` + `timezone` used to compute desired arrival in UTC for the current day.
- `polling_window_start`/`end` define when cron should collect samples relative to arrival (defaults to [traffic_free_seconds, 2×traffic_free_seconds]).
- Cron selects routes where current local time falls within `arrival - window_end` and `arrival - window_start` and where `active_days_mask` includes current weekday.
- UI exposes presets for "weekdays", "weekends", or "all days" that map onto the `active_days_mask` bitset while still permitting advanced customization later.
- Each cron run processes each eligible route once; duplicates avoided by checking last sample timestamp within same 5-minute bucket.

## 8. API Surface
- `POST /api/routes` – Create route; triggers background geocode + baseline computation.
- `GET /api/routes` – List routes with metadata.
- `GET /api/routes/{id}` – Route detail.
- `PATCH /api/routes/{id}` – Update route; recomputes baseline if origin/destination change.
- `DELETE /api/routes/{id}` – Remove route.
- `GET /api/routes/{id}/history?days=30` – Return sampled data points for charts.
- `GET /api/routes/{id}/summary` – Return current best departure recommendation and latest stats.
- `POST /api/routes/{id}/refresh` (optional) – Manual ingestion trigger for admins.
- Cron endpoint: `POST /api/cron/ingest` – Protected by `VERCEL_CRON_SECRET` header.

## 9. Frontend Plan
- **Access** – Public dashboard remains unauthenticated for now; admin tooling will be environment-protected until multi-user auth is prioritized.
- **Landing Page** – Overview copy + route list (server component). Selecting a route navigates to detail view.
- **Route Detail** – Hero tile “Leave in X mins” fed by summary endpoint (revalidated every minute). Chart component plotting `duration_with_traffic`/`delay` for past 30 days, colored relative to `traffic_free_seconds`. Start with Recharts for its simple API, keeping the option to swap later if needs evolve.
- **Admin Pages** – Form-driven CRUD with weekday/weekend/all-day toggles, plus map preview (static map or text fallback initially). Validate inputs using shared Zod schemas.
- **Design System** – Use Tailwind CSS for fast iteration; ensure accessible color palette and keyboard navigation.

## 10. Configuration & Secrets
- `.env.example` to document `DATABASE_URL`, `SQLITE_DB_PATH`, `GOOGLE_MAPS_API_KEY`, `VERCEL_CRON_SECRET`, `NEXT_PUBLIC_ANALYTICS_ID` (optional).
- Local dev: default to SQLite at `data/app.db` when `DATABASE_URL` missing; load env via `dotenv-flow`.
- Production: configure Vercel environment variables; connect Vercel Postgres/Neon instance.

## 11. Testing Strategy
- **Unit Tests** – Repository (using SQLite in-memory), traffic service (mock google client), scheduling utilities.
- **Integration Tests** – Cron handler with mocked repository; API endpoints using Next.js route testing utilities.
- **E2E Tests** – Playwright scripts for dashboard/admin flows (triggered locally & CI optional).
- **Static Checks** – ESLint, TypeScript strict mode, Prettier.
- Automated test suite executed via `pnpm test` or `npm run test` depending on package manager (decide during scaffold).

## 12. Observability & Ops
- Structured logging to stdout for cron runs (include counts, errors, latency).
- Integrate Vercel Analytics for client behavior (optional).
- Expose health endpoint (e.g., `/api/health`) for uptime checks.
- Document runbook: how to rotate API keys, adjust cron schedule, reset sample data.

## 13. Risks & Mitigations
- **API Quota Exhaustion** – Mitigate via caching results per time bucket, configurable active routes, and alert on repeated `FAILED_QUOTA` statuses.
- **Time Zone Edge Cases** – Use `luxon` or `Temporal` polyfill for reliable conversions; write tests covering DST transitions.
- **DB Divergence Between Postgres & SQLite** – Use a migration tool (Drizzle ORM) that supports both; limit use of Postgres-only features initially.
- **Cron Execution Failures** – Add retries and log notifications; consider adding fallback job (e.g., GitHub Action) later.

## 14. Decisions from Stakeholder Feedback
1. Leave the dashboard publicly accessible for now; defer real authentication until additional users join. Admin tooling remains environment-guarded in the interim.
2. Route configuration offers presets for weekdays, weekends, or all days, backed by the `active_days_mask` bitmask.
3. Admin data export (CSV/API) stays out of scope for the initial release.
4. Adopt Recharts for charting because it provides the simplest API fit; reassess if requirements outgrow it.

## 15. Next Steps
- Proceed with Milestone 1 tasks: scaffold Next.js app, configure Vercel project, and wire cron heartbeat.
- Capture any new stakeholder feedback during Milestone 1 to keep the roadmap aligned.
