export default function Home() {
  return (
    <main className="min-h-screen bg-slate-950 text-slate-100 flex flex-col items-center justify-center p-8">
      <div className="max-w-2xl text-center space-y-6">
        <h1 className="text-4xl font-semibold">Traffic History Dashboard</h1>
        <p className="text-lg text-slate-300">
          The Next.js scaffold is ready. A Vercel cron job will soon call our
          ingestion endpoint to record route traffic snapshots every five
          minutes. Dashboard and admin surfaces arrive in upcoming milestones.
        </p>
        <ol className="space-y-2 text-left text-slate-300">
          <li>
            <span className="font-medium text-slate-100">Milestone 1:</span> verify
            <code className="mx-2 rounded bg-slate-800 px-2 py-1 text-sm text-slate-100">
              /api/cron/ingest
            </code>
            logs a heartbeat when invoked.
          </li>
          <li>
            <span className="font-medium text-slate-100">Milestone 2:</span> add the
            database abstraction and route admin APIs.
          </li>
          <li>
            <span className="font-medium text-slate-100">Milestone 3:</span> wire the
            Google Maps ingestion service and persist samples.
          </li>
        </ol>
      </div>
    </main>
  );
}
