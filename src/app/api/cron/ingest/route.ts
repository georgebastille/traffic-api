import { NextRequest } from "next/server";

type CronResponse = {
  ok: true;
  timestamp: string;
  note: string;
};

const HEARTBEAT_NOTE = "traffic ingestion heartbeat";

export async function POST(request: NextRequest) {
  const configuredSecret = process.env.VERCEL_CRON_SECRET;
  const providedSecret = request.headers.get("x-vercel-cron-secret");

  if (configuredSecret && configuredSecret !== providedSecret) {
    console.warn("[cron] invalid secret provided");
    return new Response("Unauthorized", { status: 401 });
  }

  const timestamp = new Date().toISOString();
  console.log(`[cron] heartbeat @ ${timestamp}`);

  const body: CronResponse = {
    ok: true,
    timestamp,
    note: HEARTBEAT_NOTE,
  };

  return Response.json(body);
}

export async function GET() {
  return new Response("Method Not Allowed", { status: 405 });
}

export const dynamic = "force-dynamic";
