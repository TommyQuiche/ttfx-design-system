[index.html](https://github.com/user-attachments/files/28962193/index.html)
# ttfx-design-system
ttfx-design-system
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>TTFX Design System</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:ital,wght@0,400;0,500;0,600;0,700;1,400;1,700&display=swap" rel="stylesheet">
<style>
/* =====================================================================
   TTFX DESIGN SYSTEM — DESIGN TOKENS
   Brand: premium, institutional, Swiss-regulated FX income fund (AMC).
   Tone: calm, factual, compliance-forward. Never hypey or salesy.
   ===================================================================== */
:root{
  /* --- Colour --- */
  --ttfx-paper:        #F6F5FB;   /* page background (cool off-white) */
  --ttfx-panel:        #FBFAFE;   /* raised panels / inner surfaces   */
  --ttfx-gold:         #C09D46;   /* primary accent                   */
  --ttfx-gold-soft:    #CBB274;   /* icon strokes, display numerals   */
  --ttfx-charcoal:     #514E4E;   /* dark surfaces: cards, badges     */
  --ttfx-ink:          #211D1D;   /* primary text (warm near-black)   */
  --ttfx-muted:        #7A7674;   /* secondary text                   */
  --ttfx-row:          #ECE9E4;   /* light fill rows / notes          */
  --ttfx-hairline:     #D8D4CF;   /* dividers / borders               */

  /* status (use sparingly — compliance traffic-light) */
  --ttfx-permit:       #3F8F54;
  --ttfx-caution:      #C2862C;
  --ttfx-prohibit:     #B94A44;

  /* --- Typography --- */
  --ttfx-font:         'Poppins', 'Helvetica Neue', Arial, sans-serif;
  --ttfx-fs-display:   34px;  --ttfx-fw-display: 700;  --ttfx-ls-display: -0.5px;
  --ttfx-fs-h2:        20px;  --ttfx-fw-h2:      700;
  --ttfx-fs-label:     12px;  --ttfx-fw-label:   700;  /* uppercase keys */
  --ttfx-fs-body:      15px;  --ttfx-fw-body:    400;  --ttfx-lh-body: 1.55;
  --ttfx-fs-caption:   12px;
  --ttfx-fs-stat:      40px;  /* big italic gold numerals */

  /* --- Shape & space --- */
  --ttfx-radius-card:  12px;
  --ttfx-radius-chip:  6px;
  --ttfx-border-gold:  1.4px solid var(--ttfx-gold);
  --ttfx-rule-gold:    2px;
  --ttfx-space:        24px;
}

/* =====================================================================
   BASE
   ===================================================================== */
*{ box-sizing:border-box; margin:0; padding:0; }
body{
  font-family:var(--ttfx-font);
  color:var(--ttfx-ink);
  background:var(--ttfx-paper);
  line-height:var(--ttfx-lh-body);
  -webkit-font-smoothing:antialiased;
}
.wrap{ max-width:960px; margin:0 auto; padding:56px 24px 96px; }
.eyebrow{ font-size:11px; font-weight:700; letter-spacing:1.5px; text-transform:uppercase; color:var(--ttfx-gold); }
h1{ font-size:var(--ttfx-fs-display); font-weight:var(--ttfx-fw-display); letter-spacing:var(--ttfx-ls-display); margin:6px 0 4px; }
.sub{ font-style:italic; font-weight:600; color:var(--ttfx-ink); font-size:16px; }
.rule{ height:var(--ttfx-rule-gold); background:var(--ttfx-gold); margin:20px 0 8px; }
section{ margin-top:56px; }
section > h2{ font-size:var(--ttfx-fs-h2); font-weight:var(--ttfx-fw-h2); margin-bottom:6px; }
section > p.note{ color:var(--ttfx-muted); font-size:13px; margin-bottom:20px; }

/* =====================================================================
   COMPONENT: SIGNATURE FRAME  (gold chamfered octagon + side chevrons)
   The one element TTFX is remembered by — wraps full-page documents.
   ===================================================================== */
.frame-demo{ position:relative; height:240px; }
.frame-gold{ position:absolute; inset:0; background:var(--ttfx-gold);
  clip-path:polygon(18px 0,calc(100% - 18px) 0,100% 18px,100% calc(100% - 18px),calc(100% - 18px) 100%,18px 100%,0 calc(100% - 18px),0 18px); }
.frame-panel{ position:absolute; inset:4px; background:var(--ttfx-panel);
  clip-path:polygon(15px 0,calc(100% - 15px) 0,100% 15px,100% calc(100% - 15px),calc(100% - 15px) 100%,15px 100%,0 calc(100% - 15px),0 15px);
  display:flex; align-items:center; justify-content:center; text-align:center; }
.frame-panel .nm{ font-weight:700; font-size:22px; }
.frame-panel .tag{ font-style:italic; color:var(--ttfx-gold); font-size:13px; }
.chev{ position:absolute; top:50%; width:0; height:0; border-style:solid; transform:translateY(-50%); }
.chev.l{ left:-2px; border-width:13px 0 13px 11px; border-color:transparent transparent transparent var(--ttfx-gold); }
.chev.r{ right:-2px; border-width:13px 11px 13px 0; border-color:transparent var(--ttfx-gold) transparent transparent; }

/* =====================================================================
   COMPONENT: SWATCHES
   ===================================================================== */
.swatches{ display:grid; grid-template-columns:repeat(auto-fill,minmax(150px,1fr)); gap:14px; }
.sw{ border:1px solid var(--ttfx-hairline); border-radius:var(--ttfx-radius-chip); overflow:hidden; }
.sw .chip{ height:64px; }
.sw .meta{ padding:8px 10px; }
.sw .meta b{ display:block; font-size:12px; }
.sw .meta code{ font-size:11px; color:var(--ttfx-muted); }

/* =====================================================================
   COMPONENT: CARDS  (charcoal w/ gold border  ·  light w/ accent bar)
   ===================================================================== */
.cards{ display:grid; grid-template-columns:1fr 1fr; gap:16px; }
.card-dark{ background:var(--ttfx-charcoal); border:var(--ttfx-border-gold);
  border-radius:var(--ttfx-radius-card); padding:20px 22px; }
.card-dark h3{ color:var(--ttfx-gold-soft); font-size:14px; font-weight:700; margin-bottom:8px; }
.card-dark p{ color:#E9E7E7; font-size:13px; }
.card-light{ background:var(--ttfx-row); border-left:3px solid var(--ttfx-gold);
  border-radius:var(--ttfx-radius-chip); padding:18px 20px; }
.card-light h3{ font-size:14px; font-weight:700; margin-bottom:8px; }
.card-light p{ font-size:13px; color:var(--ttfx-ink); }

/* =====================================================================
   COMPONENT: STAT BLOCK  (big italic gold numeral)
   ===================================================================== */
.stats{ display:grid; grid-template-columns:repeat(4,1fr); gap:14px; }
.stat{ background:var(--ttfx-charcoal); border:var(--ttfx-border-gold);
  border-radius:var(--ttfx-radius-card); padding:18px 14px; text-align:center; }
.stat .k{ color:#CFCCCC; font-size:10px; font-weight:700; letter-spacing:.5px; text-transform:uppercase; }
.stat .v{ color:var(--ttfx-gold-soft); font-style:italic; font-weight:700; font-size:var(--ttfx-fs-stat); line-height:1.1; margin:6px 0; }
.stat .c{ color:#CFCCCC; font-size:10px; }

/* =====================================================================
   COMPONENT: ICON BADGE  (charcoal rounded square + gold line icon)
   ===================================================================== */
.badge{ width:44px; height:44px; border-radius:11px; background:var(--ttfx-charcoal);
  display:inline-flex; align-items:center; justify-content:center; color:var(--ttfx-gold-soft); }
.badge svg{ width:24px; height:24px; stroke:currentColor; fill:none; stroke-width:1.8; stroke-linecap:round; stroke-linejoin:round; }
.badge-row{ display:flex; gap:12px; align-items:center; }
.badge-row h3{ font-size:16px; font-weight:700; }

/* =====================================================================
   COMPONENT: KEY/VALUE TABLE  (gold key cell + light value cell)
   ===================================================================== */
.kv{ width:100%; border-collapse:separate; border-spacing:0 6px; }
.kv td{ vertical-align:middle; }
.kv .k{ background:var(--ttfx-gold); color:#2A2410; font-weight:700; font-size:13px;
  padding:11px 14px; width:38%; border-radius:6px 0 0 6px; }
.kv .v{ background:var(--ttfx-row); color:var(--ttfx-ink); font-size:14px; padding:11px 14px; border-radius:0 6px 6px 0; }

/* =====================================================================
   COMPONENT: BUTTONS
   ===================================================================== */
.btns{ display:flex; gap:12px; flex-wrap:wrap; align-items:center; }
.btn{ font-family:inherit; font-size:14px; font-weight:600; border-radius:8px;
  padding:11px 22px; cursor:pointer; border:none; transition:filter .15s ease; }
.btn:hover{ filter:brightness(.94); }
.btn-primary{ background:var(--ttfx-gold); color:#231C08; }
.btn-dark{ background:var(--ttfx-charcoal); color:var(--ttfx-gold-soft); border:var(--ttfx-border-gold); }
.btn-ghost{ background:transparent; color:var(--ttfx-ink); border:1.4px solid var(--ttfx-hairline); }

/* =====================================================================
   COMPONENT: TRAFFIC-LIGHT PILLS  (introducer compliance language)
   ===================================================================== */
.pills{ display:flex; gap:10px; flex-wrap:wrap; }
.pill{ display:inline-flex; align-items:center; gap:7px; color:#fff; font-size:12px;
  font-weight:700; letter-spacing:.4px; padding:7px 14px; border-radius:6px; }
.pill.permit{ background:var(--ttfx-permit); }
.pill.caution{ background:var(--ttfx-caution); }
.pill.prohibit{ background:var(--ttfx-prohibit); }

/* type specimen */
.type-row{ display:flex; align-items:baseline; gap:16px; padding:10px 0; border-bottom:1px solid var(--ttfx-hairline); }
.type-row .lab{ width:120px; color:var(--ttfx-muted); font-size:11px; text-transform:uppercase; letter-spacing:.6px; }

@media(max-width:680px){
  .cards,.stats{ grid-template-columns:1fr 1fr; }
  .stats{ grid-template-columns:1fr 1fr; }
}
</style>
</head>
<body>
<div class="wrap">

  <!-- HEADER -->
  <header>
    <div class="eyebrow">Design System</div>
    <h1>TTFX Income Fund (AMC)</h1>
    <div class="sub">Swiss-structured access to a fully automated FX income strategy</div>
    <div class="rule"></div>
    <p class="note">Premium, institutional, compliance-forward. Calm and confident — never flashy or salesy.</p>
  </header>

  <!-- SIGNATURE -->
  <section>
    <h2>Signature — Frame</h2>
    <p class="note">Gold chamfered-octagon frame with centred side chevrons. Wraps full-page documents (fact sheets, guides).</p>
    <div class="frame-demo">
      <div class="frame-gold"></div>
      <div class="frame-panel"><div><div class="nm">TTFX Income Fund (AMC)</div><div class="tag">Qualified Investors Only · FINMA Supervised</div></div></div>
      <span class="chev l"></span><span class="chev r"></span>
    </div>
  </section>

  <!-- COLOUR -->
  <section>
    <h2>Colour</h2>
    <p class="note">Gold accent used sparingly against cream paper and charcoal surfaces.</p>
    <div class="swatches">
      <div class="sw"><div class="chip" style="background:var(--ttfx-paper);border-bottom:1px solid var(--ttfx-hairline)"></div><div class="meta"><b>Paper</b><code>#F6F5FB</code></div></div>
      <div class="sw"><div class="chip" style="background:var(--ttfx-gold)"></div><div class="meta"><b>Gold</b><code>#C09D46</code></div></div>
      <div class="sw"><div class="chip" style="background:var(--ttfx-gold-soft)"></div><div class="meta"><b>Gold soft</b><code>#CBB274</code></div></div>
      <div class="sw"><div class="chip" style="background:var(--ttfx-charcoal)"></div><div class="meta"><b>Charcoal</b><code>#514E4E</code></div></div>
      <div class="sw"><div class="chip" style="background:var(--ttfx-ink)"></div><div class="meta"><b>Ink</b><code>#211D1D</code></div></div>
      <div class="sw"><div class="chip" style="background:var(--ttfx-row)"></div><div class="meta"><b>Row</b><code>#ECE9E4</code></div></div>
      <div class="sw"><div class="chip" style="background:var(--ttfx-permit)"></div><div class="meta"><b>Permit</b><code>#3F8F54</code></div></div>
      <div class="sw"><div class="chip" style="background:var(--ttfx-caution)"></div><div class="meta"><b>Caution</b><code>#C2862C</code></div></div>
      <div class="sw"><div class="chip" style="background:var(--ttfx-prohibit)"></div><div class="meta"><b>Prohibit</b><code>#B94A44</code></div></div>
    </div>
  </section>

  <!-- TYPE -->
  <section>
    <h2>Typography — Poppins</h2>
    <p class="note">One family across all roles. Large figures set in Poppins italic, gold.</p>
    <div class="type-row"><div class="lab">Display 700</div><div style="font-size:30px;font-weight:700;letter-spacing:-.5px">Swiss-structured FX income</div></div>
    <div class="type-row"><div class="lab">Heading 700</div><div style="font-size:20px;font-weight:700">Core Investment Terms</div></div>
    <div class="type-row"><div class="lab">Label 700</div><div style="font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.5px">Target Distribution</div></div>
    <div class="type-row"><div class="lab">Body 400</div><div style="font-size:15px">Capital is held in your own brokerage account under your name.</div></div>
    <div class="type-row"><div class="lab">Stat italic</div><div style="font-size:34px;font-weight:700;font-style:italic;color:var(--ttfx-gold-soft)">6.00%</div></div>
  </section>

  <!-- STATS -->
  <section>
    <h2>Stat blocks</h2>
    <div class="stats">
      <div class="stat"><div class="k">Target Yield</div><div class="v">6.00%</div><div class="c">Per quarter</div></div>
      <div class="stat"><div class="k">Minimum</div><div class="v">$25k</div><div class="c">USD / EUR / GBP</div></div>
      <div class="stat"><div class="k">Hard Stop</div><div class="v">20%</div><div class="c">Protection floor</div></div>
      <div class="stat"><div class="k">Track Record</div><div class="v">28<span style="font-size:18px">mo</span></div><div class="c">Max DD 18.4%</div></div>
    </div>
  </section>

  <!-- BADGES -->
  <section>
    <h2>Icon badges</h2>
    <p class="note">Monochrome line icons, gold stroke, in charcoal rounded squares. No emoji.</p>
    <div class="badge-row">
      <span class="badge"><svg viewBox="0 0 24 24"><path d="M12 2l2.9 6.3 6.9.7-5.1 4.6 1.4 6.8L12 17.8 5.9 21.2l1.4-6.8L2.2 9.8l6.9-.7z" fill="currentColor" stroke="none"/></svg></span>
      <span class="badge"><svg viewBox="0 0 24 24"><path d="M4 12h13M12 6l6 6-6 6"/></svg></span>
      <span class="badge"><svg viewBox="0 0 24 24"><ellipse cx="12" cy="6" rx="7" ry="3"/><path d="M5 6v6c0 1.7 3.1 3 7 3s7-1.3 7-3V6"/><path d="M5 12v6c0 1.7 3.1 3 7 3s7-1.3 7-3v-6"/></svg></span>
      <span class="badge"><svg viewBox="0 0 24 24"><rect x="5" y="10" width="14" height="10" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/></svg></span>
    </div>
  </section>

  <!-- CARDS -->
  <section>
    <h2>Cards</h2>
    <div class="cards">
      <div class="card-dark"><h3>Performance Buffer</h3><p>Returns above the target are retained to support payout stability during lower-volatility periods.</p></div>
      <div class="card-light"><h3>Read before introducing</h3><p>The Introducer Language Guide sets out the exact wording you may and may not use.</p></div>
    </div>
  </section>

  <!-- TABLE -->
  <section>
    <h2>Key / value table</h2>
    <table class="kv">
      <tr><td class="k">ISIN</td><td class="v">CH1484374488</td></tr>
      <tr><td class="k">Issuer</td><td class="v">AFP Structured Solutions Luxembourg S.à r.l.</td></tr>
      <tr><td class="k">Governing Law</td><td class="v">Swiss Law — Jurisdiction: Zurich</td></tr>
    </table>
  </section>

  <!-- BUTTONS -->
  <section>
    <h2>Buttons</h2>
    <div class="btns">
      <button class="btn btn-primary">Request the fact sheet</button>
      <button class="btn btn-dark">Speak with the team</button>
      <button class="btn btn-ghost">Learn more</button>
    </div>
  </section>

  <!-- TRAFFIC LIGHT -->
  <section>
    <h2>Compliance pills</h2>
    <p class="note">Introducer language traffic-light. Use only in compliance contexts.</p>
    <div class="pills">
      <span class="pill permit">✓ PERMITTED</span>
      <span class="pill caution">⚠ CAUTION</span>
      <span class="pill prohibit">✕ PROHIBITED</span>
    </div>
  </section>

</div>
</body>
</html>
