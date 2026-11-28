/**
 * Cape Plaster & Pools — secure lead intake
 * Cloudflare Pages Function: /api/lead
 * Required secrets: HUBSPOT_ACCESS_TOKEN, HUBSPOT_PIPELINE_ID,
 * HUBSPOT_NEW_LEAD_STAGE, SITE_ORIGIN.
 */
const HUBSPOT_BASE = "https://api.hubapi.com";
const MAX_BODY_BYTES = 32000;
const MAX_MESSAGE_LENGTH = 2000;
const ALLOWED_SERVICES = new Set([
  "Pool renovation", "Pool replastering / resurfacing", "Plastering & finishes",
  "Tiling, paving & stonework", "Home maintenance", "Other"
]);
function json(data, status = 200, origin = "*") {
  return new Response(JSON.stringify(data), { status, headers: {
    "content-type": "application/json; charset=utf-8", "cache-control": "no-store",
    "access-control-allow-origin": origin, "access-control-allow-methods": "POST, OPTIONS",
    "access-control-allow-headers": "Content-Type", vary: "Origin"
  }});
}
function clean(value, max = 500) { return String(value ?? "").trim().replace(/[<>]/g, "").slice(0, max); }
function validEmail(value) { return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value); }
function originAllowed(request, env) {
  const requestOrigin = request.headers.get("Origin");
  const configured = env.SITE_ORIGIN || "https://www.capeplasterandpools.co.za";
  return requestOrigin === configured ? configured : null;
}
async function hubspotRequest(path, env, init = {}) {
  const response = await fetch(`${HUBSPOT_BASE}${path}`, { ...init, headers: {
    authorization: `Bearer ${env.HUBSPOT_ACCESS_TOKEN}`, "content-type": "application/json", ...(init.headers || {})
  }});
  const text = await response.text(); let body = {};
  try { body = text ? JSON.parse(text) : {}; } catch { body = { message: "Unexpected HubSpot response" }; }
  if (!response.ok) { console.error("HubSpot API error", response.status, body); throw new Error("HubSpot request failed"); }
  return body;
}
export async function onRequestOptions({ request, env }) {
  const origin = originAllowed(request, env);
  return new Response(null, { status: origin ? 204 : 403, headers: {
    "access-control-allow-origin": origin || "null", "access-control-allow-methods": "POST, OPTIONS",
    "access-control-allow-headers": "Content-Type", "access-control-max-age": "86400", vary: "Origin"
  }});
}
export async function onRequestPost({ request, env }) {
  const origin = originAllowed(request, env); if (!origin) return json({ error: "Origin not allowed" }, 403, "null");
  if (!env.HUBSPOT_ACCESS_TOKEN || !env.HUBSPOT_PIPELINE_ID || !env.HUBSPOT_NEW_LEAD_STAGE) return json({ error: "Lead service is not configured" }, 503, origin);
  if (Number(request.headers.get("content-length") || 0) > MAX_BODY_BYTES) return json({ error: "Request is too large" }, 413, origin);
  let payload; try { payload = await request.json(); } catch { return json({ error: "Invalid JSON" }, 400, origin); }
  if (clean(payload.website, 100)) return json({ ok: true }, 202, origin);
  const firstName = clean(payload.firstName, 80), lastName = clean(payload.lastName, 80), email = clean(payload.email, 160).toLowerCase();
  const phone = clean(payload.phone, 40), suburb = clean(payload.suburb, 100), service = clean(payload.service, 100);
  const message = clean(payload.message, MAX_MESSAGE_LENGTH), preferredTiming = clean(payload.preferredTiming, 120), photoLinks = clean(payload.photoLinks, 1000);
  if (!firstName || !lastName || !email || !phone || !suburb || !service || !message) return json({ error: "Please complete all required fields" }, 422, origin);
  if (!validEmail(email)) return json({ error: "Please enter a valid email" }, 422, origin);
  if (!ALLOWED_SERVICES.has(service)) return json({ error: "Invalid service" }, 422, origin);
  const contact = await hubspotRequest("/crm/v3/objects/contacts", env, { method: "POST", body: JSON.stringify({ properties: {
    firstname: firstName, lastname: lastName, email, phone, city: suburb, lifecyclestage: "lead",
    cpp_service: service, cpp_project_message: message, cpp_preferred_timing: preferredTiming,
    cpp_photo_links: photoLinks, cpp_lead_source: "Website quote form"
  }})});
  await hubspotRequest("/crm/v3/objects/deals", env, { method: "POST", body: JSON.stringify({ properties: {
    dealname: `${service} — ${suburb} — ${firstName} ${lastName}`, dealstage: env.HUBSPOT_NEW_LEAD_STAGE,
    pipeline: env.HUBSPOT_PIPELINE_ID, amount: "0", description: message, cpp_service: service,
    cpp_suburb: suburb, cpp_preferred_timing: preferredTiming, cpp_photo_links: photoLinks,
    ...(env.HUBSPOT_OWNER_ID ? { hubspot_owner_id: env.HUBSPOT_OWNER_ID } : {})
  }, associations: [{ to: { id: contact.id }, types: [{ associationCategory: "HUBSPOT_DEFINED", associationTypeId: 3 }] }] })});
  return json({ ok: true, message: "Thanks — your enquiry has been received." }, 201, origin);
}
