import { onRequestOptions, onRequestPost } from "../functions/api/lead.js";

function toWebRequest(req) {
  const protocol = req.headers["x-forwarded-proto"] || "http";
  const host = req.headers.host || "localhost:3000";
  const headers = new Headers();
  for (const [key, value] of Object.entries(req.headers)) {
    if (value !== undefined) headers.set(key, Array.isArray(value) ? value.join(",") : value);
  }
  const method = (req.method || "GET").toUpperCase();
  const init = { method, headers };
  if (method !== "GET" && method !== "HEAD") {
    init.body = req;
    init.duplex = "half";
  }
  return new Request(`${protocol}://${host}${req.url || "/api/lead"}`, init);
}

export default async function handler(req, res) {
  const request = toWebRequest(req);
  const env = process.env;
  let response;
  if (request.method === "OPTIONS") {
    response = await onRequestOptions({ request, env });
  } else if (request.method === "POST") {
    response = await onRequestPost({ request, env });
  } else {
    response = new Response(JSON.stringify({ error: "Method not allowed" }), {
      status: 405,
      headers: { "content-type": "application/json; charset=utf-8", allow: "OPTIONS, POST" }
    });
  }
  res.statusCode = response.status;
  response.headers.forEach((value, key) => res.setHeader(key, value));
  res.end(Buffer.from(await response.arrayBuffer()));
}
