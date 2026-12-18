// Family Day Out: automatic customer emails + daily check. Deploy with "Verify JWT" OFF.
// Called by the database (pg_net) with {"id": "<listing id>"} when a listing changes, and by pg_cron with {"daily": true}.
// Safe to call by anyone: it only sends the email a listing is due, once (tracked in listings.notified),
// and the daily run happens at most once every 20 hours.
// Secrets: BREVO_API_KEY. SUPABASE_URL and the service key are provided automatically.
import { createClient } from "npm:@supabase/supabase-js@2";

const SITE = "https://www.familydayout.com.au";
const ADMIN_BCC = "abhijay.376@gmail.com";            // copy of every customer email
const FROM = { name: "Family Day Out", email: "hello@familydayout.com.au" };
const IND: Record<string, string> = {
  "indoor-play-centres": "Indoor play", "cafes-restaurants": "Cafes and restaurants", "swim-schools": "Swim schools",
  "pools-water-parks": "Pools and water parks", "kids-classes-activities": "Kids classes", "school-holiday-programs": "School holiday programs",
  "party-venues-entertainers": "Party venues and entertainers", "zoos-farms-wildlife-parks": "Zoos, farms and wildlife parks",
  "museums-galleries": "Museums and galleries", "climbing-gyms": "Climbing gyms", "cinemas": "Cinemas", "shopping-centres": "Shopping centres",
  "holiday-parks": "Holiday parks", "sailing-water-sports": "Sailing and water sports", "gaming": "Gaming and video game parties", "family-photography": "Family photographers", "other": "Other" };
const FAMILY = /\b(kid|kids|child|children|family|families|parent|parents|toddler|toddlers|baby|babies|teen|teens|junior|juniors|school|play|party|parties|class|classes|lesson|lessons|holiday|camp|playground|park|museum|zoo|farm|sailing|swim|cafe)\b/i;
const BAD = /\b(fuck|shit|cunt|porn|xxx|casino|viagra|crypto|bitcoin|escort|loan shark)\b/i;

function serviceKey(): string {
  const k = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY");
  if (k) return k;
  try { const j = JSON.parse(Deno.env.get("SUPABASE_SECRET_KEYS") || "{}"); return j.default || Object.values(j)[0] as string; } catch { return ""; }
}
const db = createClient(Deno.env.get("SUPABASE_URL")!, serviceKey(), { auth: { persistSession: false } });
const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
const esc = (s: unknown) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]!));

let SUBN: Record<string, string> | null = null;
async function subName(slug: string) {
  if (!SUBN) { try { const a = await (await fetch(SITE + "/dashboard/suburbs.json")).json(); SUBN = Object.fromEntries(a); } catch { SUBN = {}; } }
  return SUBN![slug] || slug.replace(/-/g, " ").replace(/\b\w/g, (c) => c.toUpperCase());
}

function wrap(title: string, body: string, btn?: [string, string]) {
  return `<div style="background:#f3f6fb;padding:24px 12px;font-family:Arial,Helvetica,sans-serif;color:#1c2a44">
<div style="max-width:560px;margin:0 auto;background:#ffffff;border-radius:14px;overflow:hidden;border:1px solid #e3e8f0">
<div style="background:#1c2a44;padding:16px 22px"><span style="background:#ffc83d;color:#1c2a44;font-weight:bold;padding:3px 8px;border-radius:6px">FDO</span> <span style="color:#ffffff;font-weight:bold;font-size:17px">Family Day Out</span></div>
<div style="padding:22px;font-size:15px;line-height:1.5"><h2 style="margin:0 0 14px;font-size:20px">${title}</h2>${body}
${btn ? `<p style="margin:20px 0"><a href="${btn[1]}" style="background:#1c2a44;color:#ffffff;text-decoration:none;padding:12px 20px;border-radius:10px;font-weight:bold;display:inline-block">${btn[0]}</a></p>` : ""}
<p style="margin:0;color:#5b6577;font-size:13px">Questions? Just reply to this email.</p></div></div>
<p style="text-align:center;color:#8a93a3;font-size:12px;margin:14px 0 0">Family Day Out · Things to do with kids in Victoria · familydayout.com.au</p></div>`;
}
const P = (t: string) => `<p style="margin:0 0 14px">${t}</p>`;
const UL = (items: string[]) => `<ul style="margin:0 0 14px;padding-left:20px">${items.map((i) => `<li style="margin:4px 0">${i}</li>`).join("")}</ul>`;
const A = (href: string, text: string) => `<a href="${href}" style="color:#1c2a44">${esc(text)}</a>`;

async function send(to: string, subject: string, html: string, bcc = true) {
  const key = Deno.env.get("BREVO_API_KEY");
  if (!key || !to) return false;
  const body: any = { sender: FROM, replyTo: FROM, to: [{ email: to }], subject, htmlContent: html };
  if (bcc && to.toLowerCase() !== ADMIN_BCC) body.bcc = [{ email: ADMIN_BCC }];
  const r = await fetch("https://api.brevo.com/v3/smtp/email", {
    method: "POST", headers: { "api-key": key, "content-type": "application/json", accept: "application/json" }, body: JSON.stringify(body) });
  if (!r.ok) console.log("brevo error", r.status, await r.text());
  return r.ok;
}
async function addContact(email: string) {
  const key = Deno.env.get("BREVO_API_KEY"); if (!key) return;
  await fetch("https://api.brevo.com/v3/contacts", { method: "POST",
    headers: { "api-key": key, "content-type": "application/json", accept: "application/json" },
    body: JSON.stringify({ email, updateEnabled: true }) }).catch(() => {});
}

const isSponsored = (l: any) => l.status === "live" && ["local", "regional"].includes(l.plan) && l.payment === "active" && (!l.paid_until || new Date(l.paid_until) > new Date());
const pageUrl = (l: any) => `${SITE}/business/?id=${l.id}`;
const dirUrl = (l: any) => (l.industry && l.industry !== "other") ? `${SITE}/business-directory/${l.industry}/` : null;
const hash = (s: string) => { let h = 0; for (const c of s) h = (h * 31 + c.charCodeAt(0)) | 0; return String(h); };

function score(l: any) {
  let s = 0; const tips: string[] = [];
  if ((l.description || "").length >= 150) s += 25; else tips.push("Write a longer description (150+ characters): what families can do and the ages it suits");
  if ((l.photos || []).length) s += 20; else tips.push("Add a photo");
  if (l.website || l.booking_url) s += 15; else tips.push("Add your website or booking link");
  if (l.address) s += 10; else tips.push("Add your street address");
  if (l.hours) s += 10; else if (l.plan !== "free") tips.push("Add your opening hours");
  if (l.prices) s += 10; else if (l.plan !== "free") tips.push("Add your prices");
  if (l.phone || l.email) s += 10;
  return { s: Math.min(100, s + (l.plan === "free" ? 20 : 0)), tips };
}

async function notifyListing(id: string) {
  const { data: l } = await db.from("listings").select("*").eq("id", id).maybeSingle();
  if (!l) return "no listing";
  const { data: prof } = await db.from("profiles").select("email").eq("id", l.owner).maybeSingle();
  const to = prof?.email; if (!to) return "no email";
  const n = { ...(l.notified || {}) }; const done: string[] = [];
  const name = esc(l.name); const dash = `${SITE}/dashboard/`;

  if (!n.received && l.status !== "live") {
    await addContact(to);
    if (await send(to, `We've got your listing: ${l.name}`, wrap("Thanks, we've got your listing", P(`Thanks for adding <b>${name}</b> to Family Day Out.`) +
      P("We check every new listing and will email you as soon as it's live, or if anything needs changing.") +
      P("While you wait, you can add photos, your opening hours and a booking link in your dashboard. Complete listings get more clicks from parents."),
      ["Open my dashboard", dash]))) { n.received = new Date().toISOString(); done.push("received"); }
  }
  if (l.status === "live" && !n.live) {
    const sub = l.suburb_slug ? `${SITE}/vic/${l.suburb_slug}/` : null; const dir = dirUrl(l);
    const { tips } = score(l);
    const links = [A(pageUrl(l), "Your listing page")];
    if (sub) links.push(A(sub, `Things to do with kids in ${l.suburb || "your suburb"}`) + " (you're in the Local businesses box)");
    if (dir) links.push(A(dir, `${IND[l.industry] || "Category"} directory, Victoria`));
    let body = P(`Good news: <b>${name}</b> is now live on Family Day Out.`) + P("Parents can find you here:") + UL(links);
    if (tips.length) body += P("<b>Make it stand out:</b>") + UL(tips.map(esc));
    body += P("Log in any time to update your details, add photos or change your hours.");
    if (!isSponsored(l)) body += P(`<b>Want to be at the top?</b> With a Local plan ($9/month) your listing shows first, marked Sponsored, on up to 10 suburb pages you choose, plus your category page. Regional ($19/month) covers 20 suburbs. Upgrade from your dashboard any time.`);
    if (await send(to, `Your listing is live: ${l.name}`, wrap("Your listing is live", body, ["Manage my listing", dash]))) { n.live = new Date().toISOString(); done.push("live"); }
  }
  if (l.status === "changes" && l.review_notes && n.changes !== hash(l.review_notes)) {
    if (await send(to, `A quick change needed: ${l.name}`, wrap("A quick change is needed", P(`Thanks for your listing for <b>${name}</b>. Before it goes live, please update the following:`) +
      `<div style="background:#fff3cc;border-radius:10px;padding:12px 14px;margin:0 0 14px">${esc(l.review_notes).replace(/\n/g, "<br>")}</div>` +
      P("Make the change in your dashboard and save. We'll check it again and email you."), ["Update my listing", dash]))) { n.changes = hash(l.review_notes); done.push("changes"); }
  }
  if (isSponsored(l)) {
    const subs: string[] = l.sponsor_suburbs || [];
    const sig = l.plan + ":" + [...subs].sort().join(",");
    if (n.sponsor !== sig) {
      const lim = l.plan === "regional" ? 20 : 10;
      const pages: string[] = [];
      for (const s of subs) pages.push(A(`${SITE}/vic/${s}/`, `${await subName(s)}: things to do with kids`));
      if (l.suburb_slug && !subs.includes(l.suburb_slug)) pages.unshift(A(`${SITE}/vic/${l.suburb_slug}/`, `${l.suburb || await subName(l.suburb_slug)} (your own suburb)`));
      const dir = dirUrl(l); if (dir) pages.push(A(dir, `${IND[l.industry] || "Category"} directory, Victoria`));
      pages.push(A(pageUrl(l), "Your listing page"));
      let body = P(`Thanks for choosing the <b>${l.plan === "regional" ? "Regional" : "Local"}</b> plan. <b>${name}</b> now shows at the top of these pages, marked Sponsored:`) + UL(pages);
      if (subs.length < lim) body += P(`You've picked ${subs.length} of your ${lim} suburbs. Add the rest in your dashboard and they'll switch on straight away. We'll send you an updated list.`);
      body += P("You can change your suburbs, photos and details any time. Your receipt comes separately from Stripe.");
      if (await send(to, `You're now Sponsored on Family Day Out: ${l.name}`, wrap("You're now Sponsored", body, ["Manage my listing", dash]))) { n.sponsor = sig; done.push("sponsor"); }
    }
  } else if (n.sponsor && ["past_due", "cancelled"].includes(l.payment)) {
    if (await send(to, `Your Sponsored spots are paused: ${l.name}`, wrap("Your Sponsored spots are paused", P(`We couldn't renew the paid plan for <b>${name}</b>, so its Sponsored spots are paused. Your free listing is still live.`) +
      P("To switch them back on, update your card using the link in Stripe's email, or upgrade again from your dashboard."), ["Open my dashboard", dash]))) { n.sponsor = null; done.push("paused"); }
  }
  if (done.length) await db.from("listings").update({ notified: n }).eq("id", id);
  return done.join(",") || "nothing due";
}


async function notifyEvent(id: string) {
  const { data: e } = await db.from("events").select("*").eq("id", id).maybeSingle();
  if (!e) return "no event";
  const { data: l } = await db.from("listings").select("name,suburb,suburb_slug").eq("id", e.listing_id).maybeSingle();
  const { data: prof } = await db.from("profiles").select("email").eq("id", e.owner).maybeSingle();
  const to = prof?.email; if (!to) return "no email";
  const n = { ...(e.notified || {}) }; const done: string[] = []; const dash = `${SITE}/dashboard/`;
  const when = new Date(e.starts_on + "T00:00:00").toLocaleDateString("en-AU", { weekday: "long", day: "numeric", month: "long", year: "numeric" });
  if (e.status === "live" && !n.live) {
    const links = [A(`${SITE}/event/?id=${e.id}`, "Your event page"), A(`${SITE}/events/`, "What's on")];
    if (l?.suburb_slug) links.push(A(`${SITE}/vic/${l.suburb_slug}/`, `Things to do with kids in ${l.suburb || "your suburb"}`));
    if (await send(to, `Your event is live: ${e.title}`, wrap("Your event is live", P(`<b>${esc(e.title)}</b> (${esc(when)}) is now on Family Day Out. Parents can find it here:`) + UL(links) +
      P("You can edit or add events any time in your dashboard."), ["Manage my events", dash]))) { n.live = new Date().toISOString(); done.push("live"); }
  }
  if (e.status === "changes" && e.review_notes && n.changes !== hash(e.review_notes)) {
    if (await send(to, `A quick change needed: ${e.title}`, wrap("A quick change is needed", P(`Thanks for adding <b>${esc(e.title)}</b>. Before it goes live, please update the following:`) +
      `<div style="background:#fff3cc;border-radius:10px;padding:12px 14px;margin:0 0 14px">${esc(e.review_notes).replace(/\n/g, "<br>")}</div>` +
      P("Make the change in your dashboard and save. We'll check it again and email you."), ["Update my event", dash]))) { n.changes = hash(e.review_notes); done.push("changes"); }
  }
  if (done.length) await db.from("events").update({ notified: n }).eq("id", id);
  return done.join(",") || "nothing due";
}

async function reviewEvents(approved: string[], back: string[], flagged: string[]) {
  const { data: todo } = await db.from("events").select("*").eq("needs_review", true).in("status", ["review", "live"]);
  for (const e of todo || []) {
    const text = [e.title, e.description, e.price, e.times].join(" ");
    if (BAD.test(text) || ((e.description || "").match(/https?:\/\//g)?.length || 0) > 2) { flagged.push(`Event: ${esc(e.title)} – unsuitable words or too many links. Left for you to check.`); continue; }
    const missing: string[] = [];
    if ((e.description || "").trim().length < 20) missing.push("Add a short description: what happens, the ages it suits and anything parents should bring.");
    if (missing.length && e.status === "review") {
      await db.from("events").update({ status: "changes", review_notes: missing.join("\n"), needs_review: false }).eq("id", e.id);
      back.push(`Event: ${esc(e.title)} – ${esc(missing.join(" "))}`);
    } else {
      await db.from("events").update({ status: "live", needs_review: false, review_notes: null }).eq("id", e.id);
      approved.push(`Event: ${esc(e.title)} (${e.starts_on})`);
    }
  }
}

async function daily() {
  const { data: run } = await db.from("job_runs").select("last_run").eq("name", "daily").maybeSingle();
  if (run?.last_run && Date.now() - new Date(run.last_run).getTime() < 20 * 3600e3) return "already ran";
  await db.from("job_runs").upsert({ name: "daily", last_run: new Date().toISOString() });
  const since = new Date(Date.now() - 24 * 3600e3).toISOString();
  const { data: todo } = await db.from("listings").select("*").eq("needs_review", true).in("status", ["review", "live"]);
  const approved: string[] = [], back: string[] = [], flagged: string[] = [];
  for (const l of todo || []) {
    const text = [l.name, l.description, l.hours, l.prices].join(" ");
    const links = (l.description || "").match(/https?:\/\//g)?.length || 0;
    const { s, tips } = score(l);
    if (BAD.test(text) || links > 2) {
      flagged.push(`${esc(l.name)} (${esc(l.suburb || "")}): unsuitable words or too many links. Left for you to check.`); continue;
    }
    const famlinked = /^https:\/\/(www\.)?familydayout\.com\.au\//i.test(l.claimed_page || "");
    if (!famlinked && !FAMILY.test([l.name, l.description, l.subcategory].join(" "))) {
      flagged.push(`${esc(l.name)} (${esc(l.suburb || "")}): the listing doesn't mention kids, families or an activity. Left for you to check.`); continue;
    }
    const missing: string[] = [];
    if (!l.industry) missing.push("Pick your industry.");
    if (!l.suburb_slug) missing.push("Pick your suburb from the list.");
    const linked = /^https:\/\/(www\.)?familydayout\.com\.au\//i.test(l.claimed_page || "");
    if (!linked && (l.description || "").trim().length < 40) missing.push("Add a description for parents (at least a couple of sentences): what families can do there and the ages it suits.");
    if (missing.length && l.status === "review") {
      await db.from("listings").update({ status: "changes", review_notes: missing.join("\n"), needs_review: false, score: s, reviewed_at: new Date().toISOString() }).eq("id", l.id);
      back.push(`${esc(l.name)} (${esc(l.suburb || "")}): ${esc(missing.join(" "))}`);
    } else {
      await db.from("listings").update({ status: "live", needs_review: false, score: s, reviewed_at: new Date().toISOString(),
        review_notes: tips.length ? "Tips to get more clicks: " + tips.join(". ") + "." : null }).eq("id", l.id);
      approved.push(`${esc(l.name)} (${esc(l.suburb || "")})${l.status === "live" ? " – edits checked" : " – now live"}`);
    }
  }
  await reviewEvents(approved, back, flagged);
  const { count: users } = await db.from("profiles").select("id", { count: "exact", head: true }).gte("created_at", since);
  const { data: paid } = await db.from("listings").select("name,plan,payment,suburb").in("plan", ["local", "regional"]);
  const { data: allL } = await db.from("listings").select("status");
  const tot: Record<string, number> = {}; for (const x of allL || []) tot[x.status] = (tot[x.status] || 0) + 1;
  const { data: admins } = await db.from("profiles").select("email").eq("is_admin", true);
  const body = P(`<b>New sign-ups (24 hours):</b> ${users ?? 0}`) +
    P("<b>Approved by the daily check:</b>") + UL(approved.length ? approved : ["None"]) +
    P("<b>Sent back for changes:</b>") + UL(back.length ? back : ["None"]) +
    P("<b>Need you to look:</b>") + UL(flagged.length ? flagged : ["None"]) +
    P("<b>Paid listings:</b>") + UL((paid || []).length ? paid!.map((p) => `${esc(p.name)} (${esc(p.suburb || "")}) – ${p.plan}, payment ${p.payment}`) : ["None yet"]) +
    P(`<b>All listings:</b> ${Object.entries(tot).map(([k, v]) => `${v} ${k}`).join(", ") || "none"}`);
  for (const a of admins || []) await send(a.email, `Family Day Out daily summary: ${approved.length} approved, ${flagged.length} to check`,
    wrap("Daily summary", body, ["Open the admin dashboard", `${SITE}/dashboard/`]), false);
  return `approved ${approved.length}, back ${back.length}, flagged ${flagged.length}`;
}

Deno.serve(async (req) => {
  if (req.method !== "POST") return new Response("ok");
  let b: any = {}; try { b = await req.json(); } catch { /* empty */ }
  try {
    if (b.daily) return new Response(await daily());
    if (b.id && UUID.test(b.id)) return new Response(await notifyListing(b.id));
    if (b.event_id && UUID.test(b.event_id)) return new Response(await notifyEvent(b.event_id));
    return new Response("nothing to do", { status: 400 });
  } catch (e) { console.log(e); return new Response("error", { status: 500 }); }
});
