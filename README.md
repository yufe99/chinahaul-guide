# ChinaHaul.guide — China Shopping Guide

**Site: https://chinahaul.guide** (domain registered at Dynadot 2026-12-17; DNS binding is the owner's step — until then the site runs on its Cloudflare Pages preview URL)

English-language guide to the "China haul": free tax-refund calculator, empty-suitcase checklist, visa-free checker, policy explainers (visa-free entry, 240-hour transit, departure/instant tax refund, Alipay/WeChat Pay, eSIM, customs), city shopping guides, category guides, cheaper-in-China price pages and a long-tail blog.

Monetization (hybrid, honest labelling): free tools/lists today; 45-day Haul Pass ($14.99 one-off, no auto-renewal; Google login + Waffo checkout live in production), Haul Letter waitlist (real opt-in stored in KV via /api/newsletter/subscribe; newsletter planned monthly, not sending yet), planned consult/lead-gen, planned labelled affiliate links (none live yet).

Build: `python3 build.py` -> `site/` static pages. Deploy: `python3 deploy.py` -> Cloudflare Pages project `chinahaul` (preview only; no custom domain binding in code).
