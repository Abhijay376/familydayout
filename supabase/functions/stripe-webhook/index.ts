// Stripe webhook -> Supabase. Deploy with "Verify JWT" OFF.
// Secrets needed (Edge Functions > Secrets): STRIPE_WEBHOOK_SECRET (whsec_...). SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY are provided automatically.
import Stripe from "npm:stripe@17";
import { createClient } from "npm:@supabase/supabase-js@2";

const stripe = new Stripe("sk_unused", { apiVersion: "2024-06-20" }); // only used to check signatures
const crypto = Stripe.createSubtleCryptoProvider();
function serviceKey(): string {
  const k = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY");
  if (k) return k;
  try { const j = JSON.parse(Deno.env.get("SUPABASE_SECRET_KEYS") || "{}"); return j.default || Object.values(j)[0] as string; } catch { return ""; }
}
const db = createClient(Deno.env.get("SUPABASE_URL")!, serviceKey(), { auth: { persistSession: false } });
const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

function periodEnd(sub: any): string | null {
  const t = sub.current_period_end ?? sub.items?.data?.[0]?.current_period_end;
  return t ? new Date(t * 1000).toISOString() : null;
}

async function saveSub(sub: any) {
  const price = sub.items?.data?.[0]?.price ?? {};
  await db.from("stripe_subs").upsert({
    id: sub.id, customer: typeof sub.customer === "string" ? sub.customer : sub.customer?.id,
    product: typeof price.product === "string" ? price.product : price.product?.id,
    interval: price.recurring?.interval ?? null, status: sub.status,
    period_end: periodEnd(sub), updated_at: new Date().toISOString(),
  });
  await db.rpc("apply_sub", { p_sub: sub.id });
}

Deno.serve(async (req) => {
  if (req.method !== "POST") return new Response("ok");
  const sig = req.headers.get("stripe-signature") ?? "";
  const body = await req.text();
  let event: any;
  try {
    event = await stripe.webhooks.constructEventAsync(body, sig, Deno.env.get("STRIPE_WEBHOOK_SECRET")!, undefined, crypto);
  } catch (e) {
    return new Response("Bad signature", { status: 400 });
  }
  // keep a log (also stops double-processing)
  const { error: dup } = await db.from("stripe_events").insert({ id: event.id, type: event.type, payload: event.data.object });
  if (dup && dup.code === "23505") return new Response("already done");

  const o = event.data.object;
  try {
    if (event.type === "checkout.session.completed" && o.mode === "subscription") {
      const ref = o.client_reference_id;
      if (ref && UUID.test(ref) && o.subscription) {
        await db.from("listings").update({ stripe_subscription: o.subscription, stripe_customer: o.customer }).eq("id", ref);
        await db.rpc("apply_sub", { p_sub: o.subscription });
      }
    } else if (event.type.startsWith("customer.subscription.")) {
      await saveSub(o);
    }
  } catch (e) {
    console.error(e);
    return new Response("error", { status: 500 });
  }
  return new Response("ok");
});
