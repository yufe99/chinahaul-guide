// ChinaHaul.guide account header + pricing checkout wiring.
// Degrades honestly: sign-in shows a planned state until Google OAuth
// is configured; the buy button stays disabled until /api/pay/status
// reports ready (test checkout -> audit -> production sequence).
(function () {
  "use strict";
  var slot = document.getElementById("account-slot");
  function el(html) { var d = document.createElement("span"); d.innerHTML = html; return d.firstChild; }
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
    return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }

  function renderSignedOut(signInReady) {
    if (!slot) return;
    if (signInReady) {
      slot.innerHTML = '<a href="/api/auth/google/start?returnTo=' +
        encodeURIComponent(location.pathname) + '">Sign in</a>';
    } else {
      slot.innerHTML = '<a href="/account/" title="Google sign-in is in setup">Sign in</a>';
    }
  }
  function renderSignedIn(me) {
    if (!slot) return;
    var label = me.plan === "haul-pass" ? "Haul Pass" : "Free";
    var until = me.pass_until_iso ? " · to " + me.pass_until_iso.slice(0, 10) : "";
    var avatar = me.picture
      ? '<img src="' + esc(me.picture) + '" alt="" width="22" height="22" style="border-radius:50%;vertical-align:-5px;margin-right:6px">'
      : "";
    slot.innerHTML = '<a href="/account/">' + avatar + esc(me.name || me.email) +
      " · " + label + until + "</a>";
  }

  var signInReady = false;
  fetch("/api/auth/config").then(function (r) { return r.json(); }).then(function (cfg) {
    signInReady = Boolean(cfg.sign_in_ready);
    return fetch("/api/auth/me");
  }).then(function (r) {
    if (!r.ok) { renderSignedOut(signInReady); return null; }
    return r.json();
  }).then(function (me) {
    if (me && me.signedIn) renderSignedIn(me);
    window.__haulMe = me && me.signedIn ? me : null;
    document.dispatchEvent(new CustomEvent("haul-account", { detail: window.__haulMe }));
  }).catch(function () { renderSignedOut(false); });

  // Pricing page buy button.
  var buy = document.getElementById("haul-pass-buy");
  if (buy) {
    var note = document.getElementById("haul-pass-status");
    fetch("/api/pay/status").then(function (r) { return r.json(); }).then(function (st) {
      if (st.ready) {
        buy.disabled = false;
        buy.textContent = "Buy Haul Pass — $14.99";
        if (note) note.textContent = st.test_mode
          ? "Checkout is in test mode (owner only) while we complete payment review."
          : "One payment, 45 days, no auto-renewal. 14-day refund while unused.";
      } else if (note) {
        note.textContent = "Checkout is in test mode (owner only) while we complete payment review; public sales open after approval. Everything else on this site is free today.";
      }
    }).catch(function () { /* stays disabled with planned copy */ });
    buy.addEventListener("click", function () {
      buy.disabled = true;
      fetch("/api/waffo/checkout", { method: "POST", headers: { "content-type": "application/json" },
        body: JSON.stringify({ plan: "haul-pass" }) })
        .then(function (r) { return r.json().then(function (d) { return { ok: r.ok, d: d }; }); })
        .then(function (res) {
          if (res.ok && res.d.checkout_url) { location.href = res.d.checkout_url; return; }
          if (res.d.error === "auth_required") {
            location.href = "/api/auth/google/start?returnTo=/pricing/"; return;
          }
          buy.disabled = false;
          if (note) note.textContent = "Checkout is not open yet (" + (res.d.error || "setup") +
            "). Nothing was charged.";
        }).catch(function () { buy.disabled = false; });
    });
  }
})();
