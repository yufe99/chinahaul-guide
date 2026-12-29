// ChinaHaul.guide API surface — Cloudflare Pages Functions.
//
// Google OAuth + HMAC session, Waffo dual-mode test/prod ONE-TIME
// checkout for the 45-day Haul Pass, webhook entitlement crediting,
// and the gated premium content pack, stored in the HAUL_KV namespace:
//
//   user:<email>                 account + entitlement record
//   waffo:setup-test|setup-live  Waffo store setup record per mode
//   waffo:order:<id>             pending/credited checkout orders
//   waffo:dedup:<env>-<eventId>  webhook idempotency markers
//   waffo:event:<env>-<eventId>  verified webhook event log (diagnostics)
//   newsletter:<email>           Haul Letter waitlist opt-in record
//   newsletter-rl:<ip-hash>      short-lived signup rate-limit counter
//
// Canonical offer (pricing / terms / privacy / refund / FAQ aligned):
//   Free $0: all guides, field guides, blog and the three tools, no
//     account required. Nothing already published is paywalled.
//   Haul Pass $14.99: ONE payment, 45 days of premium pack access
//     (printable field-guide checklists, one-day itinerary print
//     sheets, tax-refund form checklist + tracker template,
//     China-vs-home price-check worksheet). No auto-renewal.
//     14-day refund while unused (premium pack not opened).
//   Consult $29: planned only, not sold through this checkout.
//
// Every route answers honestly for its environment: with no Google
// credentials or no Waffo key bound, the affected paths say so
// (sign_in_ready=false / store_not_ready / 503) and the site copy
// keeps describing checkout as planned until /api/pay/status is ready.

const SITE_ORIGIN = "https://chinahaul.guide";
const PRICING_PATH = "/pricing/";
const WAFFO_SUCCESS_URL = `${SITE_ORIGIN}/account/?waffo_success=1`;
const WAFFO_WEBHOOK_URL = `${SITE_ORIGIN}/api/waffo/webhook`;

export const HAUL_PASS = {
  plan: "haul-pass",
  name: "ChinaHaul Haul Pass — 45 days",
  amount: "14.99",
  currency: "USD",
  days: 45,
  autoRenew: false,
  refundDays: 14,
};

function json(body, status = 200, extraHeaders = {}) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "content-type": "application/json; charset=utf-8", ...extraHeaders },
  });
}
function wantsBrowser(request) {
  return (request.headers.get("accept") ?? "").includes("text/html");
}

// --- KV storage -------------------------------------------------------------
const kvBound = (env) => Boolean(env.HAUL_KV);
const userKey = (email) => `user:${email.toLowerCase()}`;
async function kvJson(env, key) {
  if (!kvBound(env)) return null;
  const raw = await env.HAUL_KV.get(key);
  if (!raw) return null;
  try { return JSON.parse(raw); } catch { return null; }
}
async function kvPut(env, key, value, opts) {
  await env.HAUL_KV.put(key, JSON.stringify(value), opts);
}
function kvNotBound() {
  return json({ error: "kv_not_bound", hint: "Bind the HAUL_KV namespace (wrangler.toml kv_namespaces id) first." }, 503);
}

// --- Auth: Google OAuth + HMAC session cookie -------------------------------
const SESSION_COOKIE = "haul_session";
const HINT_COOKIE = "shipsite_session_hint";
const STATE_COOKIE = "haul_oauth_state";

export function googleConnected(env) {
  return Boolean(env.GOOGLE_CLIENT_ID && env.GOOGLE_CLIENT_SECRET && env.SESSION_SECRET);
}
const b64url = (buf) => btoa(String.fromCharCode(...new Uint8Array(buf))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
const b64urlJson = (obj) => b64url(new TextEncoder().encode(JSON.stringify(obj)));
function unb64url(str) {
  const pad = str.replace(/-/g, "+").replace(/_/g, "/") + "=".repeat((4 - (str.length % 4)) % 4);
  return Uint8Array.from(atob(pad), (c) => c.charCodeAt(0));
}
async function hmac(env, data) {
  const key = await crypto.subtle.importKey("raw", new TextEncoder().encode(env.SESSION_SECRET), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  return b64url(await crypto.subtle.sign("HMAC", key, new TextEncoder().encode(data)));
}
async function makeSession(env, email) {
  const payload = b64urlJson({ email, exp: Date.now() + 30 * 24 * 3600 * 1000 });
  return `${payload}.${await hmac(env, payload)}`;
}
async function readSession(request, env) {
  if (!env.SESSION_SECRET) return null;
  const cookie = request.headers.get("cookie") ?? "";
  let token = null;
  for (const part of cookie.split(";")) {
    const [k, ...v] = part.trim().split("=");
    if (k === SESSION_COOKIE) token = decodeURIComponent(v.join("="));
  }
  if (!token || !token.includes(".")) return null;
  const [payload, sig] = token.split(".");
  if ((await hmac(env, payload)) !== sig) return null;
  try {
    const data = JSON.parse(new TextDecoder().decode(unb64url(payload)));
    if (!data.email || data.exp < Date.now()) return null;
    return data;
  } catch { return null; }
}
function sessionCookies(token) {
  return [
    `${SESSION_COOKIE}=${encodeURIComponent(token)}; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=${30 * 24 * 3600}`,
    `${HINT_COOKIE}=1; Path=/; Secure; SameSite=Lax; Max-Age=${30 * 24 * 3600}`,
  ];
}
function clearCookies() {
  return [
    `${SESSION_COOKIE}=; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=0`,
    `${HINT_COOKIE}=; Path=/; Secure; SameSite=Lax; Max-Age=0`,
  ];
}
function safeReturnTo(value) {
  return typeof value === "string" && value.startsWith("/") && !value.startsWith("//") ? value : "/";
}

// --- Entitlement --------------------------------------------------------------
// plan: "free" | "haul-pass". pass_until (ms) is the expiry; a pass
// granted by a Waffo TEST payment must not carry into production.
function passActive(user, env) {
  if (!user || user.plan !== "haul-pass" || !user.pass_until) return false;
  const testGranted = user.pass_source === "test" || user.pass_environment === "test";
  if (testGranted && env && String(env.WAFFO_ENVIRONMENT || "test").trim().toLowerCase() === "prod") return false;
  return user.pass_until > Date.now();
}
async function loadUser(env, email) {
  return (await kvJson(env, userKey(email))) ?? { email: email.toLowerCase(), plan: "free" };
}
function accountView(user, env) {
  const active = passActive(user, env);
  return {
    email: user.email,
    name: user.name ?? null,
    picture: user.picture ?? null,
    plan: active ? "haul-pass" : "free",
    plan_label: active ? "Haul Pass" : "Free",
    pass_active: active,
    pass_until: active ? user.pass_until : null,
    pass_until_iso: active ? new Date(user.pass_until).toISOString() : null,
    pass_days_left: active ? Math.max(0, Math.ceil((user.pass_until - Date.now()) / 86400000)) : 0,
    auto_renew: false,
  };
}
async function authMe(request, env) {
  const session = await readSession(request, env);
  if (!session) return json({ signedIn: false, error: "no_session" }, 401);
  const user = await loadUser(env, session.email);
  const view = accountView(user, env);
  return json({ signedIn: true, user: view, ...view });
}
async function logout(request) {
  const headers = new Headers();
  for (const c of clearCookies()) headers.append("set-cookie", c);
  if (wantsBrowser(request) && request.headers.get("x-requested-with") !== "fetch") {
    headers.set("location", new URL("/", request.url).toString());
    return new Response(null, { status: 303, headers });
  }
  headers.set("content-type", "application/json; charset=utf-8");
  return new Response(JSON.stringify({ ok: true }), { status: 200, headers });
}
async function googleStart(request, env, url) {
  if (!googleConnected(env)) {
    if (wantsBrowser(request)) return Response.redirect(new URL("/account/?sign_in=google_auth_not_configured", request.url).toString(), 302);
    return json({ error: "google_auth_not_configured", sign_in_ready: false }, 409);
  }
  const state = crypto.randomUUID();
  const returnTo = safeReturnTo(url.searchParams.get("returnTo") || "/account/");
  const google = new URL("https://accounts.google.com/o/oauth2/v2/auth");
  google.searchParams.set("client_id", env.GOOGLE_CLIENT_ID);
  google.searchParams.set("redirect_uri", `${url.origin}/api/auth/google/callback`);
  google.searchParams.set("response_type", "code");
  google.searchParams.set("scope", "openid email profile");
  google.searchParams.set("state", state);
  const headers = new Headers({ location: google.toString() });
  headers.append("set-cookie", `${STATE_COOKIE}=${encodeURIComponent(b64urlJson({ state, returnTo }))}; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=600`);
  return new Response(null, { status: 302, headers });
}
async function googleCallback(request, env, url) {
  const code = url.searchParams.get("code");
  const state = url.searchParams.get("state");
  const cookie = request.headers.get("cookie") ?? "";
  let expected = null, returnTo = "/account/";
  for (const part of cookie.split(";")) {
    const [k, ...v] = part.trim().split("=");
    if (k === STATE_COOKIE) {
      try { const d = JSON.parse(new TextDecoder().decode(unb64url(decodeURIComponent(v.join("="))))); expected = d.state; returnTo = d.returnTo || "/account/"; } catch { /* invalid */ }
    }
  }
  if (!code || !state || state !== expected) return json({ error: "oauth_state_invalid" }, 400);
  if (!googleConnected(env)) return json({ error: "google_auth_not_configured", sign_in_ready: false }, 400);
  if (!kvBound(env)) return kvNotBound();
  const tokenRes = await fetch("https://oauth2.googleapis.com/token", {
    method: "POST",
    headers: { "content-type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({
      code,
      client_id: env.GOOGLE_CLIENT_ID,
      client_secret: env.GOOGLE_CLIENT_SECRET,
      redirect_uri: `${url.origin}/api/auth/google/callback`,
      grant_type: "authorization_code",
    }),
  });
  if (!tokenRes.ok) return json({ error: "google_token_exchange_failed" }, 502);
  const tokens = await tokenRes.json();
  const infoRes = await fetch("https://openidconnect.googleapis.com/v1/userinfo", {
    headers: { authorization: `Bearer ${tokens.access_token}` },
  });
  if (!infoRes.ok) return json({ error: "google_userinfo_failed" }, 502);
  const info = await infoRes.json();
  if (!info.email || info.email_verified === false) return json({ error: "google_email_unverified" }, 403);
  const existing = await kvJson(env, userKey(info.email));
  const user = {
    ...(existing ?? {}),
    email: info.email.toLowerCase(),
    name: info.name ?? null,
    picture: info.picture ?? null,
    plan: existing?.plan ?? "free",
    pass_until: existing?.pass_until ?? null,
    created_at: existing?.created_at ?? new Date().toISOString(),
    last_login_at: new Date().toISOString(),
  };
  // Waffo store review: the reviewer mailbox gets a pass so the review
  // team can test the premium pack.
  if (user.email === "waffotester@gmail.com" && !passActive(user, env)) {
    user.plan = "haul-pass";
    user.pass_until = Date.now() + HAUL_PASS.days * 24 * 3600 * 1000;
    user.pass_source = "reviewer"; user.pass_environment = "prod";
  }
  await kvPut(env, userKey(user.email), user);
  const headers = new Headers({ location: new URL(safeReturnTo(returnTo), url.origin).toString() });
  for (const c of sessionCookies(await makeSession(env, user.email))) headers.append("set-cookie", c);
  headers.append("set-cookie", `${STATE_COOKIE}=; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=0`);
  return new Response(null, { status: 302, headers });
}

// --- Premium pack (gated content; public pages stay free/indexable) ---------
const PREMIUM_PACK = {
  title: "Haul Pass premium pack",
  sections: [
    { id: "field-checklists", title: "Printable field-guide checklists",
      items: ["Huaqiangbei floor-by-floor buying checklist (SEG / Huaqiang / Yuanwang / Feiyang)",
        "Yiwu district-by-district sourcing checklist with MOQ questions",
        "Guangzhou wholesale-market checklist (Shisanhang / Shahe / Baima)",
        "Silk, pearl and jade authenticity checks (Suzhou / Beijing Hongqiao)"] },
    { id: "itinerary-sheets", title: "One-day itinerary print sheets",
      items: ["Shanghai, Shenzhen–Huaqiangbei, Guangzhou, Beijing, Chengdu, Chongqing hour-by-hour sheets with metro exits"] },
    { id: "refund-tracker", title: "Tax-refund form checklist + tracker",
      items: ["Per-purchase tracker: store, date, amount, form number, instant-refund vs airport claim, 90-day deadline",
        "Airport claim order of operations and document envelope checklist"] },
    { id: "price-worksheet", title: "China-vs-home price-check worksheet",
      items: ["Basket worksheet with ~9%/~6% net refund, card FX fee and luggage-fee lines so the saving is honest"] },
  ],
};
async function passContent(request, env) {
  const session = await readSession(request, env);
  if (!session) return json({ error: "auth_required", sign_in: "/api/auth/google/start?returnTo=/pass/" }, 401);
  if (!kvBound(env)) return kvNotBound();
  const user = await loadUser(env, session.email);
  if (!passActive(user, env)) {
    return json({ error: "pass_required", plan: "free", pricing: PRICING_PATH,
      hint: "The premium pack is part of the 45-day Haul Pass. All guides and tools remain free." }, 403);
  }
  // First premium-pack open marks the pass "used" for the 14-day
  // unused-refund rule.
  if (!user.pass_first_used_at) {
    user.pass_first_used_at = new Date().toISOString();
    await kvPut(env, userKey(user.email), user);
  }
  return json({ ok: true, ...accountView(user, env), pack: PREMIUM_PACK });
}

// --- Waffo one-time checkout --------------------------------------------------
// Sealed until the owner runs /api/waffo/admin-setup (creates the
// one-time Haul Pass product + webhook in the Waffo store, setup
// record in KV). Dual mode via WAFFO_ENVIRONMENT=test|prod (default test):
//   test: WAFFO_TEST_PRIVATE_KEY (secret) + WAFFO_TEST_STORE_ID (var),
//         setup record waffo:setup-test, test webhook (testMode:true).
//         Test checkout/webhook credit ONLY the owner email, source=test.
//   prod: WAFFO_PRIVATE_KEY (secret) + WAFFO_STORE_ID (var),
//         setup record waffo:setup-live, live webhook.
// WAFFO_MERCHANT_ID is account-wide. Store ID may also come from
// ?storeId=STO_... on the first admin-setup run of that mode.
// Sequence: test checkout end-to-end -> Waffo audit -> prod keys ->
// admin-setup again -> verify ready/live checkout amount.
const WAFFO_OWNER = "yufe99@gmail.com";
function waffoMode(env) {
  const test = String(env.WAFFO_ENVIRONMENT || "test").trim().toLowerCase() !== "prod";
  return {
    test,
    environment: test ? "test" : "prod",
    privateKey: test ? env.WAFFO_TEST_PRIVATE_KEY : env.WAFFO_PRIVATE_KEY,
    privateKeyName: test ? "WAFFO_TEST_PRIVATE_KEY" : "WAFFO_PRIVATE_KEY",
    storeId: test ? env.WAFFO_TEST_STORE_ID : env.WAFFO_STORE_ID,
    storeIdName: test ? "WAFFO_TEST_STORE_ID" : "WAFFO_STORE_ID",
    setupKey: test ? "waffo:setup-test" : "waffo:setup-live",
  };
}
const WAFFO_WEBHOOK_EVENTS = ["order.completed", "refund.succeeded"];
const waffoConfigured = (env) => Boolean(env.WAFFO_MERCHANT_ID && String(waffoMode(env).privateKey || "").trim());
async function readWaffoSetup(env) { try { return await kvJson(env, waffoMode(env).setupKey); } catch { return null; } }
async function waffoReady(env) {
  if (!waffoConfigured(env) || !kvBound(env)) return null;
  const setup = await readWaffoSetup(env);
  return setup?.ready && setup.products?.["haul-pass"] ? setup : null;
}
function waffoKeyBytes(raw) {
  const s = String(raw || "").replace(/-----BEGIN [^-]+-----/g, "").replace(/-----END [^-]+-----/g, "").replace(/\s+/g, "");
  const bin = atob(s); return Uint8Array.from(bin, (c) => c.charCodeAt(0));
}
async function waffoPost(env, path, bodyObj) {
  const bodyStr = JSON.stringify(bodyObj);
  const ts = Math.floor(Date.now() / 1000).toString();
  const hash = b64url(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(bodyStr))).replace(/-/g, "+").replace(/_/g, "/");
  const hashB64 = hash + "=".repeat((4 - (hash.length % 4)) % 4);
  const key = await crypto.subtle.importKey("pkcs8", waffoKeyBytes(waffoMode(env).privateKey), { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" }, false, ["sign"]);
  const sig = await crypto.subtle.sign("RSASSA-PKCS1-v1_5", key, new TextEncoder().encode(`POST\n${path}\n${ts}\n${hashB64}`));
  const sigB64 = btoa(String.fromCharCode(...new Uint8Array(sig)));
  const res = await fetch(`https://api.waffo.ai${path}`, {
    method: "POST",
    headers: { "Content-Type": "application/json", "X-Merchant-Id": env.WAFFO_MERCHANT_ID, "X-Timestamp": ts, "X-Signature": sigB64 },
    body: bodyStr, signal: AbortSignal.timeout(20000),
  });
  return { status: res.status, data: await res.json().catch(() => null) };
}
const unwrap = (e) => (e && typeof e === "object" ? (e.data && typeof e.data === "object" ? e.data : e) : null);

async function waffoAdminSetup(request, env, url) {
  const session = await readSession(request, env);
  if (!session) return json({ error: "not_signed_in" }, 401);
  if (session.email.toLowerCase() !== WAFFO_OWNER) return json({ error: "forbidden" }, 403);
  if (!kvBound(env)) return kvNotBound();
  const mode = waffoMode(env);
  if (!waffoConfigured(env)) return json({ ok: false, error: "waffo_not_configured", environment: mode.environment, hint: `Set ${mode.privateKeyName} secret (${mode.environment} key) on the Pages project first.` }, 503);
  const existing = (await readWaffoSetup(env)) || {};
  const storeId = url.searchParams.get("storeId") || mode.storeId || existing.store_id || null;
  if (!storeId) return json({ ok: false, error: "store_id_required", environment: mode.environment, hint: `Set ${mode.storeIdName} var, or visit /api/waffo/admin-setup?storeId=STO_xxx signed in as owner.` }, 503);
  const products = { ...(existing.products || {}) };
  const createdNow = [];
  if (!products["haul-pass"]) {
    const created = await waffoPost(env, "/v1/actions/onetime-product/create-product", {
      storeId,
      name: mode.test ? `${HAUL_PASS.name} (test)` : HAUL_PASS.name,
      prices: { USD: { amount: HAUL_PASS.amount, taxCategory: "digital_goods" } },
      successUrl: WAFFO_SUCCESS_URL,
    });
    const d = unwrap(created.data); const product = (d && (d.product || d)) || {};
    if (created.status >= 300 || !product.id) return json({ ok: false, step: "create_haul_pass", http_status: created.status, response: created.data }, 502);
    const pub = await waffoPost(env, "/v1/actions/onetime-product/publish-product", { id: product.id });
    if (pub.status >= 300) products["haul-pass_publish_warning"] = pub.status;
    products["haul-pass"] = product.id; createdNow.push("haul-pass");
  }
  let webhookRegistered = Boolean(existing.webhook_registered && existing.store_id === storeId && existing.webhook_events_v === 1);
  if (!webhookRegistered) {
    const hook = await waffoPost(env, "/v1/actions/store/add-webhook", {
      storeId, channel: "http", url: WAFFO_WEBHOOK_URL,
      events: WAFFO_WEBHOOK_EVENTS, testMode: mode.test,
    });
    if (hook.status >= 300) return json({ ok: false, step: "add_webhook", http_status: hook.status, response: hook.data }, 502);
    webhookRegistered = true;
  }
  const setup = {
    store_id: storeId, products, ready: Boolean(products["haul-pass"]),
    amount: HAUL_PASS.amount, currency: HAUL_PASS.currency, days: HAUL_PASS.days,
    webhook_url: WAFFO_WEBHOOK_URL, webhook_registered: webhookRegistered,
    webhook_events_v: 1, webhook_events: WAFFO_WEBHOOK_EVENTS,
    environment: mode.environment, test_mode: mode.test, at: new Date().toISOString(),
  };
  await kvPut(env, mode.setupKey, setup);
  return json({ ok: true, environment: mode.environment, test_mode: mode.test, created_now: createdNow, setup });
}

async function waffoCheckout(request, env) {
  if (request.method !== "POST") return json({ error: "method_not_allowed" }, 405);
  const session = await readSession(request, env);
  if (!session) return json({ error: "auth_required", sign_in: `/api/auth/google/start?returnTo=${PRICING_PATH}` }, 401);
  const mode = waffoMode(env);
  if (mode.test && session.email.toLowerCase() !== WAFFO_OWNER) {
    return json({ error: "test_mode_owner_only", environment: "test" }, 403);
  }
  const setup = await waffoReady(env);
  if (!setup) return json({ error: "store_not_ready", environment: mode.environment }, 503);
  const orderId = `ord_${Date.now().toString(36)}_${crypto.randomUUID().slice(0, 8)}`;
  const order = {
    id: orderId, email: session.email.toLowerCase(), plan: HAUL_PASS.plan,
    amount: HAUL_PASS.amount, currency: HAUL_PASS.currency, days: HAUL_PASS.days,
    status: "pending", created_at: new Date().toISOString(),
    environment: mode.environment, test_mode: mode.test, source: mode.test ? "test" : "waffo",
  };
  await kvPut(env, `waffo:order:${orderId}`, order);
  const sess = await waffoPost(env, "/v1/actions/checkout/create-session", {
    productId: setup.products["haul-pass"], currency: "USD", buyerEmail: order.email,
    orderMerchantExternalId: orderId,
    metadata: { plan: HAUL_PASS.plan, email: order.email, environment: mode.environment },
  });
  const d = unwrap(sess.data);
  const checkoutUrl = d && (d.checkoutUrl || (d.session && d.session.checkoutUrl));
  if (sess.status >= 300 || !checkoutUrl) return json({ error: "checkout_failed", http_status: sess.status, response: sess.data }, 502);
  order.waffo_session_id = d.sessionId || null;
  await kvPut(env, `waffo:order:${orderId}`, order);
  return json({ checkout_url: checkoutUrl, order_id: orderId, plan: HAUL_PASS.plan,
    amount: HAUL_PASS.amount, environment: mode.environment, test_mode: mode.test });
}

// Waffo platform public keys (from official SDK; test then production).
const WAFFO_WEBHOOK_KEYS = [
  "MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAxnmRY6yMMA3lVqmAU6ZGb1sjL/+r/z6E+ZjkXaDAKiqOhk9rpazni0bNsGXwmftTPk9jy2wn+j6JHODD/WH/SCnSfvKkLIjy4Hk7BuCgB174C0ydan7J+KgXLkOwgCAxxB68t2tezldwo74ZpXgnF49opzMvQ9prEwIAWOE+kV9iK6gx/AckSMtHIHpUesoPDkldpmFHlB2qpf1vsFTZ5kD6DmGl+2GIVK01aChy2lk8pLv0yUMu18v44sLkO5M44TkGPJD9qG09wrvVG2wpOTVCn1n5pP8P+HRLcgzbUB3OlZVfdFurn6EZwtyL4ZD9kdkQ4EZE/9inKcp3c1h4xwIDAQAB",
  "MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAz+xApdTIb4ua+DgZKQ54iBsD82ybyhGCLRETONW4Jgbb3A8DUM1LqBk6r/CmTOCHqLalTQHNigvP3R5zkDNXiRJz6gA4MJ/+8K0+mnEE2RISQzN+Qu65TNd6svb+INm/kMaftY4uIXr6y6kchtTJdwnQhcKdAL2v7h7IFnkVelQsKxDdb2PqX8xX/qwd01iXvMcpCCaXovUwZsxH2QN5ZKBTseJivbhUeyJCco4fdUyxOMHe2ybCVhyvim2uxAl1nkvL5L8RCWMCAV55LLo09OhmLahz/DYNu13YLVP6dvIT09ZFBYU6Owj1NxdinTynlJCFS9VYwBgmftosSE1UdwIDAQAB",
];
async function verifyWaffoWebhook(raw, header) {
  if (!header) return null;
  let t = "", v1 = "";
  for (const pair of header.split(",")) {
    const i = pair.indexOf("="); if (i < 0) continue;
    const k = pair.slice(0, i).trim(), v = pair.slice(i + 1).trim();
    if (k === "t") t = v; else if (k === "v1") v1 = v;
  }
  if (!t || !v1) return null;
  const ts = Number(t);
  if (!Number.isNaN(ts) && Math.abs(Date.now() - ts) > 5 * 60 * 1000) return null;
  let sig; try { sig = waffoKeyBytes(v1); } catch { return null; }
  for (let i = 0; i < WAFFO_WEBHOOK_KEYS.length; i++) {
    try {
      const key = await crypto.subtle.importKey("spki", waffoKeyBytes(WAFFO_WEBHOOK_KEYS[i]), { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" }, false, ["verify"]);
      if (await crypto.subtle.verify("RSASSA-PKCS1-v1_5", key, sig, new TextEncoder().encode(`${t}.${raw}`))) return i === 0 ? "test" : "prod";
    } catch { /* next key */ }
  }
  return null;
}

async function waffoWebhook(request, env) {
  if (request.method !== "POST") return json({ error: "method_not_allowed" }, 405);
  const raw = await request.text();
  const hookEnv = await verifyWaffoWebhook(raw, request.headers.get("X-Waffo-Signature"));
  if (!hookEnv) return new Response("invalid signature", { status: 401 });
  if (!kvBound(env)) return kvNotBound(); // 503 so Waffo retries once KV is bound
  let evt; try { evt = JSON.parse(raw); } catch { return new Response("bad json", { status: 400 }); }
  const type = evt.eventType || request.headers.get("X-Waffo-Event") || evt.type || "";
  const done = (result, extra = {}) => json({ received: true, result, ...extra });
  if (!WAFFO_WEBHOOK_EVENTS.includes(type)) return done("ignored_type", { ignored: type });
  const d = (evt.data && typeof evt.data === "object") ? evt.data : {};
  const externalId = d.orderMerchantExternalId || d.merchantExternalId || (d.order && d.order.merchantExternalId) || evt.orderMerchantExternalId || null;
  const eventId = evt.id || d.orderId || externalId;
  if (eventId) {
    const dedupKey = `waffo:dedup:${hookEnv}-${eventId}`;
    if (await kvJson(env, dedupKey).catch(() => null)) return done("duplicate");
    await kvPut(env, dedupKey, { at: new Date().toISOString(), type });
    // Verified-event log, short retention, for diagnosing mismatches.
    await kvPut(env, `waffo:event:${hookEnv}-${eventId}`,
      { at: new Date().toISOString(), type, externalId }, { expirationTtl: 30 * 24 * 3600 });
  }
  let order = externalId ? await kvJson(env, `waffo:order:${externalId}`).catch(() => null) : null;
  const meta = d.orderMetadata || d.metadata || {};
  const email = (order?.email || d.buyerEmail || meta.email || "").toLowerCase();
  if (!email) return done("no_buyer", { warning: "no_buyer" });
  // Test-mode payments credit only the owner, so a test checkout can
  // never hand a real visitor a free pass.
  if (hookEnv === "test" && email !== WAFFO_OWNER) return done("ignored_test_non_owner", { environment: "test" });
  const user = await loadUser(env, email);
  if (!user.created_at) user.created_at = new Date().toISOString();

  if (type === "refund.succeeded") {
    if (order) { order.status = "refunded"; order.refunded_at = new Date().toISOString();
      await kvPut(env, `waffo:order:${order.id}`, order); }
    if (user.pass_environment === hookEnv || hookEnv === "prod") {
      user.plan = "free"; user.pass_until = Date.now();
      user.updated_at = new Date().toISOString();
      await kvPut(env, userKey(email), user);
    }
    return done("refund_recorded", { environment: hookEnv });
  }
  // order.completed
  if (order?.status === "credited") return done("already_credited");
  if (hookEnv === "test" && user.pass_environment === "prod" && passActive(user, env)) {
    return done("ignored_test_over_prod", { environment: "test" });
  }
  const now = Date.now();
  const base = passActive(user, env) && user.pass_environment === hookEnv
    ? Math.max(now, user.pass_until) : now; // stacking extends, never shortens
  user.plan = "haul-pass";
  user.pass_until = base + HAUL_PASS.days * 24 * 3600 * 1000;
  user.pass_source = hookEnv === "test" ? "test" : "waffo";
  user.pass_environment = hookEnv;
  user.pass_purchased_at = new Date().toISOString();
  user.pass_first_used_at = null;
  user.updated_at = new Date().toISOString();
  await kvPut(env, userKey(email), user);
  if (order) {
    order.status = "credited"; order.credited_at = new Date().toISOString();
    await kvPut(env, `waffo:order:${order.id}`, order);
  }
  return done("credited", { plan: HAUL_PASS.plan, pass_until: user.pass_until,
    environment: hookEnv, source: user.pass_source });
}

// Fallback when the webhook lags: reports the account's current
// entitlement and the latest order state for this buyer. It never
// credits on its own — crediting stays webhook-only (verified
// signature, idempotent by order/event id).
async function waffoReconcile(request, env) {
  const session = await readSession(request, env);
  if (!session) return json({ error: "auth_required" }, 401);
  if (!kvBound(env)) return kvNotBound();
  const user = await loadUser(env, session.email);
  const view = accountView(user, env);
  return json({ ok: true, upgraded: view.pass_active, ...view,
    environment: waffoMode(env).environment,
    hint: view.pass_active ? undefined
      : "If you just paid, the webhook may still be in flight — wait a minute and reload. If it persists, email hello@chinahaul.guide with your order id." });
}

async function payStatus(env) {
  const mode = waffoMode(env);
  const setup = await waffoReady(env);
  return json({
    keysBound: waffoConfigured(env),
    ready: Boolean(setup),
    environment: mode.environment,
    test_mode: mode.test,
    mode: setup ? (mode.test ? "test" : "live") : "setup",
    provider: "waffo",
    product: { plan: HAUL_PASS.plan, name: HAUL_PASS.name, amount: HAUL_PASS.amount,
      currency: HAUL_PASS.currency, days: HAUL_PASS.days, auto_renew: false,
      refund_days_unused: HAUL_PASS.refundDays },
  });
}

// --- Haul Letter waitlist (real opt-in, stored in KV) -------------------------
// The newsletter itself is planned, not sending yet; the waitlist form
// stores an explicit opt-in (unchecked consent box in the UI) so the
// first issue can go to people who asked for it. No address is sold or
// shared. Unsubscribe: token link in every future issue, or email
// hello@chinahaul.guide (see /privacy/ and /newsletter/).
const NEWSLETTER_CONSENT_VERSION = "haul-letter-waitlist-v1";
const newsletterKey = (email) => `newsletter:${email.toLowerCase()}`;
const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

async function newsletterRateLimited(request, env) {
  const ip = request.headers.get("cf-connecting-ip") || "";
  if (!ip) return false;
  const digest = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(ip));
  const key = `newsletter-rl:${b64url(digest).slice(0, 24)}`;
  const rec = await kvJson(env, key).catch(() => null);
  const count = (rec?.count ?? 0) + 1;
  await kvPut(env, key, { count }, { expirationTtl: 3600 });
  return count > 5;
}

async function newsletterSubscribe(request, env) {
  if (request.method !== "POST") return json({ error: "method_not_allowed" }, 405);
  if (!kvBound(env)) return kvNotBound();
  let data; try { data = await request.json(); } catch { return json({ error: "bad_json" }, 400); }
  // Honeypot: bots fill the hidden "company" field; humans never see it.
  if (data.company) return json({ ok: true, status: "subscribed" });
  const email = String(data.email || "").trim().toLowerCase();
  if (!EMAIL_RE.test(email) || email.length > 254) {
    return json({ error: "invalid_email", hint: "Enter a valid email address." }, 400);
  }
  if (data.consent !== true) {
    return json({ error: "consent_required", hint: "Tick the consent box so we know you asked to join." }, 400);
  }
  if (await newsletterRateLimited(request, env)) {
    return json({ error: "rate_limited", hint: "Too many signups from this connection — try again in an hour, or email hello@chinahaul.guide." }, 429);
  }
  const source = typeof data.source === "string" && data.source.startsWith("/") && data.source.length <= 120
    ? data.source : "/newsletter/";
  const existing = await kvJson(env, newsletterKey(email));
  const now = new Date().toISOString();
  if (existing?.status === "subscribed") {
    return json({ ok: true, status: "already_subscribed",
      hint: "That address is already on the Haul Letter waitlist." });
  }
  await kvPut(env, newsletterKey(email), {
    email,
    status: "subscribed",
    consent_at: now,
    consent_version: NEWSLETTER_CONSENT_VERSION,
    source,
    unsubscribe_token: existing?.unsubscribe_token || crypto.randomUUID(),
    created_at: existing?.created_at ?? now,
    updated_at: now,
  });
  return json({ ok: true, status: "subscribed",
    hint: "You are on the Haul Letter waitlist. The newsletter is planned, not sending yet — the first issue will go to this address, with an unsubscribe link in every email." });
}

async function newsletterUnsubscribe(request, env) {
  if (request.method !== "POST") return json({ error: "method_not_allowed" }, 405);
  if (!kvBound(env)) return kvNotBound();
  let data; try { data = await request.json(); } catch { return json({ error: "bad_json" }, 400); }
  const email = String(data.email || "").trim().toLowerCase();
  const rec = EMAIL_RE.test(email) ? await kvJson(env, newsletterKey(email)) : null;
  // Token required so nobody can unsubscribe someone else's address;
  // the token travels in the unsubscribe link of every future issue.
  if (!rec || !data.token || data.token !== rec.unsubscribe_token) {
    return json({ error: "invalid_unsubscribe_link",
      hint: "Use the unsubscribe link in a Haul Letter email, or email hello@chinahaul.guide and we will remove you." }, 400);
  }
  rec.status = "unsubscribed";
  rec.unsubscribed_at = new Date().toISOString();
  rec.updated_at = rec.unsubscribed_at;
  await kvPut(env, newsletterKey(email), rec);
  return json({ ok: true, status: "unsubscribed" });
}

// --- Router -------------------------------------------------------------------
export async function handleApi(request, env) {
  const url = new URL(request.url);
  const path = url.pathname.replace(/\/+$/, "") || "/";
  const method = request.method;

  if (path === "/api/auth/config") {
    return json({
      sign_in_ready: googleConnected(env),
      google: googleConnected(env) ? { clientId: env.GOOGLE_CLIENT_ID } : null,
      product: { plan: HAUL_PASS.plan, amount: HAUL_PASS.amount, days: HAUL_PASS.days },
    });
  }
  if (path === "/api/auth/google/start" || path === "/api/auth/google" || path === "/auth/google") return googleStart(request, env, url);
  if (path === "/api/auth/google/callback" || path === "/auth/google/callback") return googleCallback(request, env, url);
  if (path === "/api/auth/me" || path === "/auth/me") {
    if (method !== "GET" && method !== "HEAD") return json({ error: "method_not_allowed" }, 405);
    return authMe(request, env);
  }
  if (path === "/api/auth/logout" || path === "/auth/logout") return logout(request);
  if (path === "/api/pass/content") return passContent(request, env);
  if (path === "/api/pay/status") return payStatus(env);
  if (path === "/api/waffo/admin-setup") return waffoAdminSetup(request, env, url);
  if (path === "/api/waffo/checkout" || path === "/api/pay/checkout") return waffoCheckout(request, env);
  if (path === "/api/waffo/webhook") return waffoWebhook(request, env);
  if (path === "/api/pay/reconcile" || path === "/api/waffo/reconcile") return waffoReconcile(request, env);
  if (path === "/api/newsletter/subscribe") return newsletterSubscribe(request, env);
  if (path === "/api/newsletter/unsubscribe") return newsletterUnsubscribe(request, env);
  return json({ error: "not_found" }, 404);
}
