# Traffic History Dashboard

Next.js application that will surface 30-day traffic history for saved routes and recommend the best time to leave right now. The project is in Milestone 1: verifying the Vercel cron heartbeat that will eventually ingest Google Maps traffic data.

## Repository Layout
- `src/` – Next.js App Router source.
- `src/app/api/cron/ingest/route.ts` – Cron endpoint that currently logs a heartbeat.
- `archive/scripts/` – Original Python CLI implementation kept for reference.
- `prompts/` – System-level design docs and milestones.

## Getting Started
1. Install dependencies:
   ```bash
   npm install
   ```
2. Copy environment template and adjust secrets as needed:
   ```bash
   cp .env.example .env
   ```
3. Run the development server:
   ```bash
   npm run dev
   ```

Visit [http://localhost:3000](http://localhost:3000) to verify the scaffold. The home page summarizes upcoming milestones.

## Cron Heartbeat
Invoke the cron endpoint locally to confirm Milestone 1:
```bash
curl -X POST http://localhost:3000/api/cron/ingest \
  -H "x-vercel-cron-secret: $(grep VERCEL_CRON_SECRET .env | cut -d'=' -f2)"
```
The server logs `/api/cron/ingest` heartbeats and returns a JSON payload. In production, configure Vercel's cron job to call this endpoint every five minutes using the same secret header.

## Next Steps
Milestone 2 introduces the database abstraction plus route admin APIs. Refer to `prompts/milestones.md` and `prompts/design.md` for the full roadmap and architectural details.
