# Traffic History Dashboard Milestones

## Milestone 0 – Repository Audit (Complete)
- Capture current Python CLI behavior, dependencies, and gaps versus target system.
- Outcome: Shared understanding that we must migrate to a Next.js + database architecture.

## Milestone 1 – Next.js Skeleton & Cron Smoke Test
- Scaffold Next.js 14 app with Vercel deployment configuration.
- Add placeholder `/api/cron/ingest` endpoint invoked by Vercel cron to log a heartbeat message.
- Verify deployment and cron execution via Vercel logs.

## Milestone 2 – Database Abstractions & Admin CRUD API
- Introduce database layer with interchangeable Postgres (production) and SQLite (local) implementations.
- Define schema for `routes` and seed sample data on first run.
- Build RESTful admin endpoints for creating, reading, updating, and deleting routes.
- Add unit tests around repository initialization and CRUD behaviors.

## Milestone 3 – Google Maps Integration & Data Ingestion
- Port `TrafficChecker` logic to a TypeScript service using Google Maps Distance Matrix API.
- Update cron handler to select active routes, request traffic data, and persist samples.
- Implement 30-day data retention purge.
- Cover service with mocks/fakes to avoid live API usage in tests.

## Milestone 4 – Dashboard Read APIs & Client Data Hooks
- Add read-only endpoints for route summaries and historical samples formatted for charts.
- Implement SWR/TanStack client hooks to consume the APIs and refresh “best time to leave now.”
- Write integration tests validating API payload shape and filtering logic.

## Milestone 5 – Dashboard UI & Visualizations
- Build landing layout with route list sidebar and route detail view showing 30-day time series.
- Render visualizations (e.g., Recharts/Visx) with traffic-free baseline color coding.
- Include responsive design checks and accessibility sweeps.

## Milestone 6 – Admin UI, Observability, & Polishing
- Create admin pages for managing routes, including geocode preview and scheduling controls.
- Add structured logging, basic alerting hooks, and document operational runbooks.
- Final QA: run full test suite, linting, type-checking, and update README/.env.example.
