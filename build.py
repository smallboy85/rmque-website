#!/usr/bin/env python3
"""Build the Rico Solar Energy Shop marketing website — read-only, static, for visitors.

Run:  python3 build.py
Reads: the hub's profile (~/RM-Que-AI-AutoBot/data/funnel/profile.json) if set.
Writes: public/index.html (the served, downloadable folder).

The site is 100% static HTML/CSS — no server, no login, no JavaScript,
nothing a visitor can edit. The only things they can do are scroll and
click the chat buttons. Deploy the folder to any static host
(Cloudflare Pages, Netlify Drop, GitHub Pages).
"""

import html
import json
from pathlib import Path

HUB_DATA = Path.home() / "RM-Que-AI-AutoBot" / "data" / "funnel"
# Served from its own folder so the generator script is never downloadable.
OUT = Path(__file__).resolve().parent / "public" / "index.html"

# ── edit these when contacts are final ────────────────────────────────────────
TELEGRAM_URL = "https://t.me/ricosolaxbot"  # where every "Chat" button points
TELEGRAM_HANDLE = "ricosolaxbot"
MESSENGER_URL = "https://m.me/RMQueOurBusiness"  # FB Page "RM Que International Business Platform" — Sofia the AI receptionist answers here (Director moved Sofia to this page 2026-12-18; NOT rmque2.0: that is his personal profile)
MESSENGER_HANDLE = "RMQueOurBusiness"
WHATSAPP_URL = "https://wa.me/639090801236"  # shop's own WhatsApp — HUMAN team replies here (Director choice 2026-12-20: human door first; shop SIM 0909-080-1236)
AUTOBOT_SITE = "https://agents.rmqueonlinebusiness.com"  # RM Que AI AutoBot platform — "the family" link (Sofia/Johnny etc. live there)
PHONES = [  # (display text, tel: link) — tap-to-call on mobile
    ("0909-080-1236", "tel:+639090801236"),
    ("0997-648-1452", "tel:+639976481452"),
]
BRAND_NAME = "Rico Solar Energy Shop"
SHOP_ADDRESS = "Block 3 Lot 5, 6000 Villa Lara Subd., Jubay, Liloan, Cebu, Philippines"
MAPS_URL = "https://maps.google.com/?q=Block+3+Lot+5+6000+Villa+Lara+Subd.+Jubay+Liloan+Cebu"

# ── package lineup — from the manufacturer-reference sizing tool ─────────────
# Complete hybrid systems, installed (labor, materials, installation included).
# `upgrade` is the estimated 2-battery total; the exact panel count is confirmed
# per roof in the free quote, so it is shown as an estimate on the site.
PACKAGES = [
    {"name": "3kW Hybrid Solar Setup", "price": 130000, "best": False,
     "items": ["1 pc 3kW inverter", "4 pcs 625W panels", "1 pc 25.6V 300Ah battery"],
     "upgrade": {"price": 190000, "detail": "2 × 25.6V 300Ah batteries"}},
    {"name": "5kW Hybrid Solar Setup", "price": 155000, "best": False,
     "items": ["1 pc 5kW inverter", "4 pcs 625W panels", "1 pc 25.6V 300Ah battery"],
     "upgrade": {"price": 238600, "detail": "2 batteries · 8 panels"}},
    {"name": "6kW Hybrid Solar Setup", "price": 215000, "best": True,
     "items": ["1 pc 6kW inverter", "6 pcs 625W bifacial panels", "1 pc 51.2V 200Ah battery"],
     "upgrade": {"price": 311800, "detail": "2 batteries · 8 panels"}},
    {"name": "6.5 kW Hybrid Solar Setup", "price": 265000, "best": False,
     "items": ["1 pc 6.5kW inverter", "8 pcs 625W bifacial panels", "1 pc 51.2V 314Ah battery"],
     "upgrade": {"price": 370000, "detail": "2 × 51.2V 314Ah batteries"}},
    {"name": "8kW Hybrid Solar Setup", "price": 295000, "best": False,
     "items": ["1 pc 8kW inverter", "10 pcs 620–630W panels", "1 pc 51.2V 314Ah battery"],
     "upgrade": {"price": 400000, "detail": "2 × 51.2V 314Ah batteries"}},
    {"name": "12kW Hybrid Solar Setup", "price": 465000, "best": False,
     "items": ["1 pc 12kW inverter", "20 pcs 620–630W panels", "1 pc 51.2V 314Ah battery"],
     "upgrade": {"price": 570000, "detail": "2 × 51.2V 314Ah batteries"}},
]


def load_json(path: Path, default):
    try:
        return json.loads(path.read_text())
    except Exception:
        return default


def package_card(pkg: dict) -> str:
    name = html.escape(pkg["name"])
    price = f"₱{pkg['price']:,.0f}"
    up = pkg.get("upgrade") or {}
    upgrade = ""
    if up:
        detail = html.escape(up.get("detail", ""))
        upgrade = (f'<details class="p-up">'
                   f'<summary>🔋 Option: Upgraded Package · est. <b>₱{up["price"]:,.0f}</b></summary>'
                   f'<span class="p-up-detail">What&apos;s added: {detail} — final setup confirmed in your free quote.</span>'
                   f'</details>')
    badge = '<div class="badge">⭐ Best Seller</div>' if pkg.get("best") else ""
    card_cls = "p-card recommended" if pkg.get("best") else "p-card"
    items = "".join(f"<li>{html.escape(i)}</li>" for i in pkg.get("items", []))
    return f"""
      <article class="{card_cls}">
        {badge}
        <div class="p-head"><h3>{name}</h3><div class="p-price">{price}</div></div>
        <ul class="p-specs">{items}</ul>
        <p class="p-inc">✅ Labor, materials &amp; installation included</p>
        {upgrade}
        <div class="p-cta-row">
          <a class="p-cta" href="{TELEGRAM_URL}" target="_blank" rel="noopener">💬 Telegram — Quote</a>
          <a class="p-cta fb" href="{MESSENGER_URL}" target="_blank" rel="noopener">💬 Messenger — Sofia (AI)</a>
        </div>
      </article>"""


def build() -> str:
    profile = load_json(HUB_DATA / "profile.json", {})
    cards = "\n".join(package_card(p) for p in PACKAGES)

    brand = html.escape(str(profile.get("name") or BRAND_NAME))
    hero_title = html.escape(str(profile.get("hero_title") or "Lower Your Electric Bill with Solar"))
    hero_text = html.escape(str(profile.get("hero_text") or (
        "Message RicoBot your monthly bill and get a free, honest solar estimate in minutes — "
        "real equipment, real prices, zero engineering talk.")))

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{brand} — Solar for Philippine Homes</title>
<meta name="description" content="Free solar estimates in minutes. Hybrid solar packages for Philippine homes — panels, inverter and battery, installed. Chat with RicoBot and lower your electric bill.">
<meta property="og:title" content="{brand} — Lower Your Electric Bill with Solar">
<meta property="og:description" content="Free solar estimate in minutes. Real equipment, honest prices, zero jargon.">
<meta property="og:type" content="website">
<meta property="og:image" content="https://solar.rmqueonlinebusiness.com/logo.jpg">
<link rel="icon" type="image/jpeg" href="logo.jpg">
<style>
  :root {{ --bg:#0a1013; --panel:#121c1f; --panel2:#182427; --line:#2b3b3d; --text:#eff7f3;
           --muted:#a0b2af; --gold:#FFD700; --gold2:#b8860b; }}
  * {{ box-sizing:border-box }}
  html {{ scroll-behavior:smooth }}
  body {{ margin:0; background:radial-gradient(ellipse at 15% 0%,rgba(255,215,0,.09),transparent 40%),
         radial-gradient(ellipse at 85% 10%,rgba(110,224,160,.06),transparent 35%),var(--bg);
         color:var(--text); font:16px/1.65 system-ui,-apple-system,sans-serif }}
  .wrap {{ max-width:1080px; margin:0 auto; padding:0 20px }}
  a {{ color:var(--gold) }}
  /* nav */
  nav {{ position:sticky; top:0; z-index:50; background:rgba(10,16,19,.9); backdrop-filter:blur(8px);
        border-bottom:1px solid var(--line) }}
  nav .wrap {{ display:flex; align-items:center; justify-content:space-between; height:60px }}
  .brand {{ display:flex; align-items:center; gap:10px; font-weight:900; letter-spacing:.06em; color:#fff; text-decoration:none; font-size:15px }}
  .brand b {{ color:var(--gold) }}
  .brand-logo {{ width:38px; height:38px; border-radius:12px; background:#fff; display:block; flex-shrink:0 }}
  .nav-links {{ display:flex; gap:22px; font-size:13.5px }}
  .nav-links a {{ color:var(--muted); text-decoration:none; font-weight:600 }}
  .nav-links a:hover {{ color:var(--gold) }}
  .btn {{ display:inline-block; background:linear-gradient(135deg,#FFD700,#b8860b); color:#0c1314;
         font-weight:800; text-decoration:none; border-radius:11px; padding:11px 20px; font-size:14px;
         transition:.15s }}
  .btn:hover {{ transform:translateY(-1px); box-shadow:0 6px 20px rgba(255,215,0,.3) }}
  .btn.ghost {{ background:transparent; color:var(--gold); border:1px solid var(--gold) }}
  .btn.ghost:hover {{ background:rgba(255,215,0,.1); box-shadow:none }}
  .btn.fb {{ background:transparent; color:#6ab3ff; border:1px solid #1877f2 }}
  .btn.fb:hover {{ background:rgba(24,119,242,.14); box-shadow:none }}
  /* hero */
  header.hero {{ text-align:center; padding:84px 0 64px }}
  .eyebrow {{ font-size:12px; letter-spacing:.16em; text-transform:uppercase; color:var(--gold); font-weight:800 }}
  header.hero h1 {{ font-size:clamp(30px,5.4vw,52px); line-height:1.12; margin:14px auto 16px; max-width:760px; color:#fff }}
  header.hero p {{ color:var(--muted); max-width:600px; margin:0 auto 30px; font-size:17px }}
  .hero-btns {{ display:flex; gap:14px; justify-content:center; flex-wrap:wrap }}
  .hero-logo {{ width:96px; height:96px; border-radius:24px; background:#fff; display:block; margin:0 auto 14px }}
  /* trust strip */
  .strip {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(170px,1fr)); gap:12px; padding:8px 0 40px }}
  .strip div {{ background:var(--panel); border:1px solid var(--line); border-radius:14px; padding:14px;
               text-align:center; font-size:13.5px; font-weight:700; color:var(--muted) }}
  .strip b {{ color:var(--gold); display:block; font-size:17px; margin-bottom:2px }}
  /* sections */
  section {{ padding:56px 0 }}
  h2.sec {{ text-align:center; font-size:clamp(24px,3.4vw,34px); margin:0 0 8px; color:#fff }}
  p.sec-sub {{ text-align:center; color:var(--muted); margin:0 auto 40px; max-width:560px }}
  /* steps */
  .steps {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(240px,1fr)); gap:16px }}
  .step {{ background:var(--panel); border:1px solid var(--line); border-radius:18px; padding:24px }}
  .step .n {{ display:inline-grid; place-items:center; width:34px; height:34px; border-radius:50%;
             background:rgba(255,215,0,.14); border:1px solid rgba(255,215,0,.4); color:var(--gold);
             font-weight:900; margin-bottom:12px }}
  .step h3 {{ margin:0 0 6px; font-size:17px; color:#fff }}
  .step p {{ margin:0; color:var(--muted); font-size:14px }}
  /* product cards */
  .p-grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(290px,1fr)); gap:20px }}
  .p-card {{ position:relative; border:1px solid rgba(255,215,0,.25); border-radius:18px; background:var(--panel2);
            padding:24px; display:flex; flex-direction:column;
            transition:border-color .25s, box-shadow .25s, transform .25s;
            box-shadow:0 8px 26px rgba(0,0,0,.35) }}
  .p-card::before {{ content:""; position:absolute; inset:-1px; border-radius:18px; pointer-events:none;
            background:radial-gradient(420px circle at 50% 0%, rgba(255,215,0,.10), transparent 60%);
            opacity:0; transition:opacity .25s }}
  .p-card:hover {{ border-color:var(--gold); transform:translateY(-4px);
            box-shadow:0 0 18px rgba(255,215,0,.28), 0 0 46px rgba(255,215,0,.14), 0 16px 40px rgba(0,0,0,.45) }}
  .p-card:hover::before {{ opacity:1 }}
  .p-card:hover .p-up {{ border-color:rgba(255,215,0,.6) }}
  .p-card.recommended {{ border-color:rgba(255,215,0,.6);
            box-shadow:0 0 16px rgba(255,215,0,.20), 0 0 42px rgba(255,215,0,.10), 0 12px 34px rgba(0,0,0,.4) }}
  .p-card.recommended:hover {{ box-shadow:0 0 22px rgba(255,215,0,.32), 0 0 60px rgba(255,215,0,.16), 0 16px 40px rgba(0,0,0,.45) }}
  .badge {{ position:absolute; top:-12px; left:20px; background:linear-gradient(135deg,#FFD700,#b8860b);
           color:#0c1314; font-size:11px; font-weight:900; padding:4px 12px; border-radius:999px }}
  .p-head {{ display:flex; justify-content:space-between; align-items:baseline; gap:12px; margin-bottom:10px }}
  .p-head h3 {{ margin:0; font-size:20px; color:var(--gold) }}
  .p-price {{ font-size:22px; font-weight:900; color:var(--gold); white-space:nowrap }}
  .p-desc {{ color:var(--muted); font-size:14px; margin:0 0 14px; flex:1 }}
  .p-meta {{ display:flex; flex-wrap:wrap; gap:8px; margin-bottom:18px }}
  .p-meta span {{ background:rgba(255,215,0,.09); border:1px solid var(--line); color:var(--muted);
                 font-size:12px; padding:4px 10px; border-radius:999px }}
  .p-cta-row {{ display:flex; gap:10px }}
  .p-cta {{ flex:1; text-align:center; text-decoration:none; font-weight:800; font-size:13.5px;
           padding:10px 6px; border-radius:10px; border:1px solid var(--gold); color:var(--gold);
           transition:.15s }}
  .p-cta:hover {{ background:rgba(255,215,0,.1) }}
  .p-cta.fb {{ border-color:#1877f2; color:#6ab3ff }}
  .p-cta.fb:hover {{ background:rgba(24,119,242,.14) }}
  .empty {{ text-align:center; color:var(--muted); grid-column:1/-1 }}
  .p-specs {{ list-style:none; margin:0 0 12px; padding:0; display:grid; gap:6px;
             color:var(--muted); font-size:14px }}
  .p-specs li::before {{ content:"⚡"; margin-right:8px; font-size:12px }}
  .p-inc {{ margin:0 0 12px; font-size:12.5px; font-weight:700; color:#7fe0b0 }}
  .p-up {{ margin:0 0 16px; font-size:13px; color:var(--muted); background:rgba(255,215,0,.06);
          border:1px dashed rgba(255,215,0,.35); border-radius:10px; padding:9px 12px }}
  .p-up summary {{ cursor:pointer; font-weight:700; color:var(--muted); list-style:none;
                  display:flex; align-items:center; gap:8px; user-select:none }}
  .p-up summary::-webkit-details-marker {{ display:none }}
  .p-up summary::before {{ content:"▸"; color:var(--gold); font-size:15px; transition:transform .2s }}
  .p-up[open] summary::before {{ transform:rotate(90deg) }}
  .p-up[open] {{ border-style:solid; border-color:rgba(255,215,0,.55) }}
  .p-up summary b {{ color:var(--gold); font-size:14.5px }}
  .p-up-detail {{ display:block; margin-top:8px; font-size:12px }}
  .p-note {{ text-align:center; color:var(--muted); font-size:12.5px; margin:18px auto 0; max-width:680px }}
  /* why */
  .why {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(240px,1fr)); gap:16px }}
  .why .step {{ text-align:center }}
  .why .ico {{ font-size:34px; margin-bottom:8px }}
  /* faq */
  details {{ background:var(--panel); border:1px solid var(--line); border-radius:14px;
            padding:16px 20px; margin-bottom:10px; max-width:720px; margin-inline:auto }}
  summary {{ cursor:pointer; font-weight:800; color:#fff }}
  details p {{ color:var(--muted); font-size:14.5px; margin:10px 0 0 }}
  /* help desk + ricobot */
  .help-grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(280px,1fr)); gap:16px }}
  .help-cat {{ background:var(--panel); border:1px solid var(--line); border-radius:18px; padding:20px }}
  .help-cat h3 {{ margin:0 0 12px; font-size:16.5px; color:#fff }}
  .help-cat details {{ background:var(--panel2); border:1px solid var(--line); border-radius:12px;
                      padding:12px 16px; margin:0 0 10px; max-width:none; font-size:14px }}
  .help-chat {{ display:flex; gap:8px; margin-top:12px; flex-wrap:wrap }}
  .help-chat a {{ font-size:12px; font-weight:800; text-decoration:none; padding:6px 12px;
                 border-radius:8px; border:1px solid var(--gold); color:var(--gold); transition:.15s }}
  .help-chat a:hover {{ background:rgba(255,215,0,.1) }}
  .help-chat a.fb {{ border-color:#1877f2; color:#6ab3ff }}
  .help-chat a.fb:hover {{ background:rgba(24,119,242,.14) }}
  .rico {{ display:flex; align-items:center; gap:16px; background:var(--panel);
          border:1px solid rgba(255,215,0,.35); border-radius:18px; padding:18px 20px;
          margin:0 auto 26px; max-width:860px; flex-wrap:wrap;
          box-shadow:0 0 20px rgba(255,215,0,.08); transition:box-shadow .25s }}
  .rico:hover {{ box-shadow:0 0 30px rgba(255,215,0,.18) }}
  .rico-avatar {{ font-size:34px; background:rgba(255,215,0,.12); border:1px solid rgba(255,215,0,.4);
          border-radius:50%; width:62px; height:62px; display:grid; place-items:center; flex-shrink:0 }}
  .rico h3 {{ margin:0 0 4px; color:#fff; font-size:17px }}
  .rico p {{ margin:0; color:var(--muted); font-size:13.5px }}
  .rico-btns {{ display:flex; gap:10px; margin-left:auto; flex-wrap:wrap }}
  @media (max-width:720px) {{ .rico-btns {{ margin-left:0 }} }}
  /* final cta + footer */
  .final {{ text-align:center; background:linear-gradient(180deg,rgba(255,215,0,.10),transparent);
           border:1px solid var(--line); border-radius:22px; padding:48px 24px }}
  footer {{ border-top:1px solid var(--line); margin-top:56px; padding:32px 0; text-align:center;
           color:var(--muted); font-size:13.5px }}
  footer .f-links {{ display:flex; gap:20px; justify-content:center; flex-wrap:wrap; margin-bottom:12px }}
  @media (max-width:720px) {{ .nav-links {{ display:none }} .brand span {{ display:none }} }}
</style>
</head>
<body>

<nav><div class="wrap">
  <a class="brand" href="#top"><img class="brand-logo" src="logo.jpg" alt="Rico Solar Energy Shop"><span><b>RICO</b> ⚡ SOLAR ENERGY SHOP</span></a>
  <div class="nav-links">
    <a href="#how">How It Works</a><a href="#packages">Packages</a><a href="#why">Why Us</a><a href="#help">Help Desk</a><a href="#ai">AI Team</a>
  </div>
  <a class="btn" href="{TELEGRAM_URL}" target="_blank" rel="noopener">💬 Chat RicoBot</a>
</div></nav>

<header class="hero" id="top"><div class="wrap">
  <img class="hero-logo" src="logo.jpg" alt="Rico Solar Energy Shop">
  <div class="eyebrow">Solar estimates in minutes</div>
  <h1>{hero_title}</h1>
  <p>{hero_text}</p>
  <div class="hero-btns">
    <a class="btn" href="{TELEGRAM_URL}" target="_blank" rel="noopener">💬 Telegram — chat RicoBot</a>
    <a class="btn fb" href="{MESSENGER_URL}" target="_blank" rel="noopener">💬 Messenger — Ask Sofia (AI)</a>
    <a class="btn ghost" href="#packages">See Our Packages ↓</a>
  </div>
</div></header>

<div class="wrap"><div class="strip">
  <div><b>₱0</b>for the estimate</div>
  <div><b>2 min</b>typical RicoBot reply</div>
  <div><b>100%</b>plain talk, no jargon</div>
  <div><b>PH-made</b>for Philippine homes</div>
</div></div>

<section id="how"><div class="wrap">
  <h2 class="sec">How it works</h2>
  <p class="sec-sub">Three easy steps — no site visit needed to start.</p>
  <div class="steps">
    <div class="step"><span class="n">1</span><h3>Send your monthly bill</h3>
      <p>Message RicoBot on Telegram and send the amount (or a photo) of your electric bill.</p></div>
    <div class="step"><span class="n">2</span><h3>RicoBot sizes your system</h3>
      <p>In minutes, RicoBot works out the right package — panels, inverter and battery for your home.</p></div>
    <div class="step"><span class="n">3</span><h3>You get a free quote</h3>
      <p>Clear price, honest savings and a payback estimate. You decide in your own time.</p></div>
  </div>
</div></section>

<section id="packages" style="background:rgba(255,215,0,.03); border-block:1px solid var(--line)"><div class="wrap">
  <h2 class="sec">Our solar packages</h2>
  <p class="sec-sub">Complete hybrid systems — panels + inverter + battery, installed. Pick a size, or chat with RicoBot and he'll match one to your bill.</p>
  <div class="p-grid">{cards}
  </div>
  <p class="p-note">Every package includes labor, materials and installation. The Option: Upgraded Package price is an estimate — we confirm the exact setup for your roof in your free quote.</p>
</div></section>

<section id="why"><div class="wrap">
  <h2 class="sec">Why Us</h2>
  <p class="sec-sub">We're the team behind the AI — and we answer our own messages.</p>
  <div class="why">
    <div class="step"><div class="ico">🗣️</div><h3>No jargon, promise</h3>
      <p>We explain everything in plain language — Taglish welcome. You'll actually understand what you're buying.</p></div>
    <div class="step"><div class="ico">⚡</div><h3>Real specs, real prices</h3>
      <p>Bifacial panels, hybrid inverters, proper battery storage — published prices, no hidden charges.</p></div>
    <div class="step"><div class="ico">🤝</div><h3>We handle it all</h3>
      <p>Sizing, proposal, installation coordination and support — one team from first message to switch-on.</p></div>
  </div>
</div></section>

<section id="help" style="background:rgba(255,215,0,.03); border-block:1px solid var(--line)"><div class="wrap">
  <h2 class="sec">Help Desk</h2>
  <p class="sec-sub">Quick answers before you even ask — tap a question to open it.</p>
  <div class="rico">
    <div class="rico-avatar">🤖</div>
    <div><h3>Hi, I'm RicoBot 👋</h3>
      <p>I'm the AI assistant of Rico Solar Energy Shop. I answer 24/7 — usually in a couple of minutes, no sales scripts.</p></div>
    <div class="rico-btns">
      <a class="btn" href="{TELEGRAM_URL}" target="_blank" rel="noopener">💬 Chat RicoBot</a>
      <a class="btn fb" href="{MESSENGER_URL}" target="_blank" rel="noopener">💬 Messenger — Sofia (AI)</a>
    </div>
  </div>
  <div class="help-grid">
    <div class="help-cat">
      <h3>💰 Bills &amp; savings</h3>
      <details><summary>How much can I really save?</summary><p>It depends on your usage — that's why the estimate is free and personal. RicoBot computes your payback from your actual bill, so you see real numbers before spending a peso.</p></details>
      <details><summary>Is the estimate really free?</summary><p>Yes — 100% free, no commitment. It's a chat message, not a contract.</p></details>
      <details><summary>What if my bill is small?</summary><p>RicoBot will tell you straight if solar isn't worth it yet. An honest "not yet" beats an expensive maybe.</p></details>
      <div class="help-chat"><a href="{TELEGRAM_URL}" target="_blank" rel="noopener">💬 Ask on Telegram</a><a class="fb" href="{MESSENGER_URL}" target="_blank" rel="noopener">💬 Ask Sofia on Messenger</a></div>
    </div>
    <div class="help-cat">
      <h3>📦 Packages &amp; upgrades</h3>
      <details><summary>Which package fits my home?</summary><p>It depends on your appliances. Send your monthly bill and RicoBot matches you to a package in minutes — from 3kW starter homes up to 12kW whole-house setups.</p></details>
      <details><summary>What is the "Upgraded Package" option?</summary><p>It adds a second battery (plus extra panels where the inverter allows) for longer night backup. We confirm the exact setup for your roof in your free quote.</p></details>
      <details><summary>What happens at night or on rainy days?</summary><p>Our hybrid packages include battery storage, so you keep power at night — and the grid backs you up automatically when needed. No dark surprises.</p></details>
      <div class="help-chat"><a href="{TELEGRAM_URL}" target="_blank" rel="noopener">💬 Ask on Telegram</a><a class="fb" href="{MESSENGER_URL}" target="_blank" rel="noopener">💬 Ask Sofia on Messenger</a></div>
    </div>
    <div class="help-cat">
      <h3>🔧 Install &amp; aftercare</h3>
      <details><summary>Do I need a site visit to start?</summary><p>No — everything starts with a chat. A site check only happens when you're ready to proceed, never before.</p></details>
      <details><summary>What's included in the price?</summary><p>The full package: panels, inverter and battery — plus labor, materials and installation. Published prices, no hidden charges.</p></details>
      <details><summary>Do I have to talk to a salesperson?</summary><p>No. Start with RicoBot — it's a chat, not a sales call. When you're ready, a real person from the team takes over.</p></details>
      <details><summary>What if I need help after installation?</summary><p>One team from first message to switch-on. Message us anytime — support doesn't end at installation.</p></details>
      <div class="help-chat"><a href="{TELEGRAM_URL}" target="_blank" rel="noopener">💬 Ask on Telegram</a><a class="fb" href="{MESSENGER_URL}" target="_blank" rel="noopener">💬 Ask Sofia on Messenger</a></div>
    </div>
  </div>
  <p class="p-note">Can't find your answer? RicoBot is online now — replies in minutes, 24/7.</p>
</div></section>

<section id="ai"><div class="wrap">
  <h2 class="sec">Two chat doors — no mix-ups</h2>
  <p class="sec-sub">So you always reach the right assistant, on purpose.</p>
  <div class="why">
    <div class="step" style="border-color:rgba(255,215,0,.45)">
      <div class="ico">⚡</div>
      <h3>RicoBot — Telegram</h3>
      <p>The solar shop's own bot. Send your monthly bill and get a free solar quote — real specs, real price, payback in minutes. <b>For solar, start here.</b></p>
      <div class="help-chat" style="justify-content:center"><a href="{TELEGRAM_URL}" target="_blank" rel="noopener">💬 Chat RicoBot</a></div>
    </div>
    <div class="step">
      <div class="ico">🤖</div>
      <h3>Sofia — Messenger</h3>
      <p>Our AI receptionist from <b>RM Que AI AutoBot</b> — the AI agents platform behind this shop. She answers general questions 24/7 and passes anything solar to the same team that installs it.</p>
      <div class="help-chat" style="justify-content:center"><a class="fb" href="{MESSENGER_URL}" target="_blank" rel="noopener">💬 Chat Sofia on Messenger</a></div>
    </div>
  </div>
  <p class="p-note">Meet the whole AI family — Sofia, Johnny and the other agents — at <a href="{AUTOBOT_SITE}" target="_blank" rel="noopener">agents.rmqueonlinebusiness.com →</a></p>
</div></section>

<section><div class="wrap"><div class="final">
  <h2 class="sec">Ready to lower your bill?</h2>
  <p class="sec-sub">RicoBot is online now — your free estimate is one message away.</p>
  <div class="hero-btns" style="margin-top:22px">
    <a class="btn" href="{TELEGRAM_URL}" target="_blank" rel="noopener">💬 Telegram — chat RicoBot</a>
    <a class="btn fb" href="{MESSENGER_URL}" target="_blank" rel="noopener">💬 Messenger — Ask Sofia (AI)</a>
    <a class="btn" href="{WHATSAPP_URL}" target="_blank" rel="noopener">💬 WhatsApp — chat with the shop</a>
  </div>
  <p class="p-note" style="margin-top:20px">All three doors are open today — Telegram (RicoBot), Messenger (Sofia) and WhatsApp (our team replies).</p>
  <p class="p-note" style="margin-top:8px">Prefer to call? 📞 {' · '.join(f'<a href="{h}">{d}</a>' for d, h in PHONES)}</p>
  <p class="p-note" style="margin-top:8px">📍 Visit us: <a href="{MAPS_URL}" target="_blank" rel="noopener">{SHOP_ADDRESS}</a></p>
</div></div></section>

<footer><div class="wrap">
  <div class="f-links">
    <a href="{TELEGRAM_URL}" target="_blank" rel="noopener">Telegram: @{TELEGRAM_HANDLE}</a>
    <a href="{MESSENGER_URL}" target="_blank" rel="noopener">Messenger (Sofia · AI): @{MESSENGER_HANDLE}</a>
    {''.join(f'<a href="{h}">📞 {d}</a>' for d, h in PHONES)}
    <a href="{MAPS_URL}" target="_blank" rel="noopener">📍 {SHOP_ADDRESS}</a>
  </div>
  <div>© 2026 {brand} · Solar made simple — free estimates, real savings, no jargon.</div>
</div></footer>

</body>
</html>"""


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build())
    LOGO = Path(__file__).resolve().parent / "logo.jpg"
    if LOGO.exists():
        (OUT.parent / "logo.jpg").write_bytes(LOGO.read_bytes())
        print(f"copied logo.jpg → public/")
    print(f"wrote {OUT} ({OUT.stat().st_size:,} bytes)")
