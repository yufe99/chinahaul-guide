// Haul Letter waitlist forms (.newsletter-form). Real opt-in: the
// address + explicit consent are POSTed to /api/newsletter/subscribe
// and stored server-side; the status line reports what actually
// happened, including failures.
(function () {
  "use strict";
  document.querySelectorAll(".newsletter-form").forEach(function (form) {
    var status = form.querySelector(".newsletter-status");
    var button = form.querySelector("button[type=submit]");
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var email = form.querySelector("input[name=email]").value.trim();
      var consent = form.querySelector("input[name=consent]").checked;
      var company = form.querySelector("input[name=company]").value;
      if (!consent) {
        status.textContent = "Tick the consent box so we know you asked to join.";
        return;
      }
      button.disabled = true;
      status.textContent = "Joining the waitlist…";
      fetch("/api/newsletter/subscribe", {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({
          email: email, consent: consent, company: company,
          source: location.pathname
        })
      }).then(function (r) {
        return r.json().then(function (d) { return { ok: r.ok, d: d }; });
      }).then(function (res) {
        button.disabled = false;
        if (res.ok && res.d.status === "subscribed") {
          status.textContent = "You are on the waitlist. The Haul Letter is planned, not sending yet — the first issue will go to " + email + ", with an unsubscribe link in every email.";
          form.reset();
        } else if (res.ok && res.d.status === "already_subscribed") {
          status.textContent = "That address is already on the Haul Letter waitlist.";
        } else {
          status.textContent = (res.d && res.d.hint) ||
            "Signup could not be completed. Nothing was stored — try again, or email hello@chinahaul.guide.";
        }
      }).catch(function () {
        button.disabled = false;
        status.textContent = "Signup could not be completed. Nothing was stored — try again, or email hello@chinahaul.guide.";
      });
    });
  });
})();
