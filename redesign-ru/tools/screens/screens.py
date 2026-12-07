# English product screens (illustrations on test data, marked EXAMPLE)
import os, sys
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

CSS = """
*{box-sizing:border-box}body{margin:0;font-family:Inter,sans-serif;background:#eef1f6;color:#0e1424;font-size:15px;-webkit-font-smoothing:antialiased}
.app{display:flex;width:1600px;min-height:100%}
.side{width:265px;background:#111a2e;color:#d6dbe6;padding:22px 18px;flex:none}
.brand{display:flex;align-items:center;gap:12px;font-weight:700;font-size:22px;color:#fff;margin:0 0 30px}
.brand img{height:34px;width:auto;display:block}.brand em{font-style:normal;color:#EA732D}
.side h6{font-size:12px;letter-spacing:.09em;color:#7f8aa3;margin:22px 12px 8px;font-weight:600}
.side a{display:block;padding:11px 12px;border-radius:9px;color:#e4e8f0;font-size:15.5px;text-decoration:none}
.side a.on{background:#24375c;color:#fff;font-weight:600}
.main{flex:1;min-width:0}
.top{height:72px;background:#fff;border-bottom:1px solid #e3e7ee;display:flex;align-items:center;padding:0 32px;gap:14px}
.crumb{flex:1;color:#7a8396;font-size:15.5px}.crumb b{color:#0e1424}
.chip{background:#fdeee4;color:#3b4a6b;border-radius:7px;padding:6px 11px;font-size:13.5px}
.ex{border:1.5px solid #e9c46a;background:#fff7dc;color:#8a5a00;border-radius:7px;padding:5px 10px;font-size:12.5px;font-weight:700;letter-spacing:.08em}
.av{width:36px;height:36px;border-radius:50%;background:#cfd6e2;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:13px;color:#33405c}
.who{color:#33405c;font-size:15px}
.body{padding:28px 32px 32px}
h1{font-size:27px;margin:0 0 6px;letter-spacing:-.01em}
.sub{color:#6b7488;font-size:15px;margin:0 0 22px}
.card{background:#fff;border:1px solid #e1e6ee;border-radius:14px;padding:18px 20px}
.grid{display:grid;gap:20px}
.k{font-size:13.5px;color:#6b7488}.v{font-size:27px;font-weight:700;margin:6px 0 4px}.n{font-size:13px;color:#6b7488}
table{width:100%;border-collapse:collapse;background:#fff}
.tbl{background:#fff;border:1px solid #e1e6ee;border-radius:14px;overflow:hidden}
th{background:#f6f8fb;text-align:left;font-weight:600;font-size:13.5px;color:#5b6477;padding:12px 14px;border-bottom:1px solid #e6eaf0}
td{padding:13px 14px;border-bottom:1px solid #edf0f4;font-size:14.5px;vertical-align:middle}
tr:last-child td{border-bottom:0}
.pill{display:inline-block;border-radius:999px;padding:4px 11px;font-size:13px;font-weight:600;white-space:nowrap}
.g{background:#e3f6ea;color:#16803c}.b{background:#e4ecfd;color:#2453c9}.y{background:#fdf1cc;color:#8a5a00}.r{background:#fde4e4;color:#b42318}.s{background:#eef0f4;color:#4b5468}
.note{background:#fdf1e8;border:1px solid #ddd3f7;color:#4b3a8c;border-radius:12px;padding:12px 16px;font-size:14.5px}
.btn{display:inline-block;border-radius:10px;padding:12px 20px;font-weight:700;font-size:15px;border:1px solid #d5dbe5;background:#fff;color:#0e1424;white-space:nowrap}
.btn.p{background:#EA732D;border-color:#EA732D;color:#fff}.btn.ok{background:#16a34a;border-color:#16a34a;color:#fff}
.bar{height:9px;border-radius:9px;background:#e7ebf1;position:relative}.bar i{position:absolute;left:0;top:0;bottom:0;border-radius:9px;background:#EA732D}
.muted{color:#6b7488}.sm{font-size:13px}
"""

NAV = [("Home", None), ("PROCUREMENT", "h"), ("New request", "new"), ("My requests", "my"), ("Deals & delivery", "deals"), ("Factory catalogue", "cat"),
       ("FINANCE", "h"), ("Expenses & invoices", "exp"), ("Payments & card", "pay"), ("CONSTRUCTION", "h"), ("Plan vs actual", "plan"),
       ("SALES & SERVICE", "h"), ("Enquiries", "enq"), ("Resident service", "res"), ("MANAGEMENT", "h"), ("Anomaly center", "anom")]

def shell(active, crumb, chip, body):
    nav = ""
    for t, k in NAV:
        if k == "h": nav += f"<h6>{t}</h6>"
        else: nav += f'<a class="{"on" if k == active else ""}">{t}</a>'
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="app">
<div class="side"><div class="brand"><img src="data:image/png;base64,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" alt="">MAGIC <em>AI</em></div>{nav}</div>
<div class="main"><div class="top"><div class="crumb">{crumb}</div><span class="chip">{chip}</span><span class="ex">EXAMPLE</span><span class="av">DD</span><span class="who">Demo Development</span></div>
<div class="body">{body}</div></div></div></body></html>"""

S = {}

S["s1-zayavka"] = shell("new", "Procurement / <b>New request</b>", "Magic AI procurement platform", """
<h1>New purchase request</h1><p class="sub">Tell us what you need — Magic AI will map items to unified codes and collect factory offers. Nothing is ordered until you confirm.</p>
<div class="grid" style="grid-template-columns:1fr 1fr 1.3fr;margin-bottom:20px">
<div class="card"><div class="k">Project and delivery site</div><div style="border:1px solid #d5dbe5;border-radius:9px;padding:11px 14px;margin-top:10px">Park Riviera, Building B · Ashdod</div></div>
<div class="card"><div class="k">Needed on site by</div><div style="border:1px solid #d5dbe5;border-radius:9px;padding:11px 14px;margin-top:10px">15.04.2027</div></div>
<div class="card" style="border:1.5px dashed #9fb4e6;background:#fff7f1;display:flex;align-items:center;gap:14px"><span style="font-size:24px">⇪</span><div><b style="font-size:16px">Upload from Excel</b><div class="muted sm">specification_building_B.xlsx · 46 lines recognized</div></div></div></div>
<div class="tbl"><table><tr><th>#</th><th>Product and specifications</th><th>Quantity</th><th>Your current price</th><th>Magic AI</th></tr>
<tr><td>1</td><td><b>Porcelain tile</b> 60×60 cm, 9 mm, rectified, R10, matte</td><td>12,000 m²</td><td>₪100 / m²</td><td><span class="pill g">code found</span></td></tr>
<tr><td>2</td><td><b>Kitchen mixer tap</b> brass, pull-out spout, chrome</td><td>120 pcs</td><td>₪480 / pc</td><td><span class="pill g">code found</span></td></tr>
<tr><td>3</td><td><b>Interior door</b> 80×210 cm, MDF, white, with hardware</td><td>360 pcs</td><td>₪1,150 / pc</td><td><span class="pill g">code found</span></td></tr>
<tr><td>4</td><td><b>Plasterboard</b> 12.5 mm, moisture-resistant, 1200×2500</td><td>900 sheets</td><td>₪38 / sheet</td><td><span class="pill y">clarify standard</span></td></tr>
<tr><td>5</td><td><b>Recessed light</b> LED 12 W, 4000K</td><td>1,400 pcs</td><td>₪62 / pc</td><td><span class="pill g">code found</span></td></tr>
<tr><td colspan="5" class="muted">… 41 more items from the file</td></tr></table></div>
<div style="display:flex;gap:16px;align-items:center;margin-top:20px"><div class="note" style="flex:1">Magic AI: 45 of 46 items mapped to codes. Plasterboard needs a standard (Israeli or EN 520) — choose it in line 4.</div><span class="btn">Save draft</span><span class="btn p">Send to tender</span></div>""")

def kpi(k, v, n, extra=""):
    return f'<div class="card" {extra}><div class="k">{k}</div><div class="v">{v}</div><div class="n">{n}</div></div>'

def prog(p, c="#EA732D"):
    return f'<div class="bar"><i style="width:{p}%;background:{c}"></i></div>'

S["s2-tender"] = shell("my", "Procurement / My requests / <b>Request 0417</b>", "Magic AI procurement platform", f"""
<h1>Request 0417 · tender in progress</h1><p class="sub">46 items · pooled order with other companies: you cannot see their names, volumes or prices, and they cannot see yours</p>
<div class="grid" style="grid-template-columns:repeat(4,1fr);margin-bottom:20px">
{kpi("Factories found","412","China, Vietnam, India, Turkey")}{kpi("Quote requests sent","1,486","email, factory form, trade platform")}{kpi("Offers received","638","factory reply — up to 5 business days")}{kpi("Your volume in the pooled order","×14","porcelain tile: 12,000 → 168,000 m²")}</div>
<div class="tbl"><table><tr><th>Item</th><th>Factories in tender</th><th>Round</th><th style="width:300px">Progress</th><th>Status</th></tr>
<tr><td><b>Porcelain tile 60×60, R10</b></td><td>38</td><td>3 of 3 · volume bargaining</td><td>{prog(92)}</td><td><span class="pill g">price set</span></td></tr>
<tr><td><b>Kitchen mixer tap, brass</b></td><td>34</td><td>3 of 3</td><td>{prog(88)}</td><td><span class="pill g">price set</span></td></tr>
<tr><td><b>Interior door 80×210</b></td><td>31</td><td>2 of 3 · discount request</td><td>{prog(61)}</td><td><span class="pill b">tender running</span></td></tr>
<tr><td><b>Plasterboard 12.5 mm</b></td><td>30</td><td>2 of 3</td><td>{prog(55)}</td><td><span class="pill b">tender running</span></td></tr>
<tr><td><b>LED light 12 W</b></td><td>42</td><td>3 of 3</td><td>{prog(95)}</td><td><span class="pill g">price set</span></td></tr>
<tr><td><b>Aluminium profile</b></td><td>30</td><td>3 of 3</td><td>{prog(100,"#94a0b5")}</td><td><span class="pill s">no cheaper offer — excluded</span></td></tr></table></div>
<div class="note" style="margin-top:20px">Magic AI · round 3: asked the 9 best factories for prices on 20, 40 and 100 containers, maximum discount, packing list and lead times. Expected result for the remaining items — 2 December.</div>""")

S["s3-predlozhenie"] = shell("my", "Procurement / My requests / <b>Request 0417 · result</b>", "Magic AI procurement platform", """
<div style="display:flex;justify-content:space-between;align-items:flex-start"><div><h1>Offer for request 0417</h1><p class="sub" style="margin-bottom:14px">Compared on full landed cost to your site, not on factory price</p>
<span class="pill g" style="font-size:14px">Price set — 31</span> &nbsp;<span class="pill b" style="font-size:14px">Tender running — 12</span> &nbsp;<b class="sm" style="color:#4b5468">&nbsp;Excluded: no cheaper offer — 3</b></div>
<div style="text-align:right"><div class="k">Difference vs your prices on 31 items</div><div style="font-size:32px;font-weight:800;color:#16803c;margin-top:8px">− ₪412,600 · −13.1%</div></div></div>
<div class="tbl" style="margin-top:20px"><div style="padding:14px 18px;border-bottom:1px solid #e6eaf0"><b>Porcelain tile 60×60 cm, 9 mm, R10</b> · 12,000 m² · your price <b>₪100 / m²</b> · needed on site 15.04.2027</div>
<table><tr><th>Factory</th><th>Factory price</th><th>Freight and insurance</th><th>Duty, fees, port</th><th>Delivery to site</th><th>Full cost</th><th>Lead time</th><th>Specification</th><th></th></tr>
<tr style="background:#f1faf4"><td><b>Factory A</b> · Foshan<div class="muted sm">on-time 96% · defects 0.4%</div></td><td>₪61.2</td><td>₪10.8</td><td>₪9.9</td><td>₪4.5</td><td><b>₪86.4</b> <span style="color:#16803c">−13.6%</span></td><td>68 days</td><td><span class="pill g">compliant</span></td><td><span class="btn ok">Select</span></td></tr>
<tr><td><b>Factory B</b> · Jinjiang<div class="muted sm">on-time 92% · defects 0.7%</div></td><td>₪62.9</td><td>₪10.8</td><td>₪9.9</td><td>₪4.5</td><td><b>₪88.1</b> <span style="color:#16803c">−11.9%</span></td><td>75 days</td><td><span class="pill g">compliant</span></td><td><span class="btn">Select</span></td></tr>
<tr><td><b>Factory C</b> · Morbi<div class="muted sm">on-time 90% · defects 0.9%</div></td><td>₪61.8</td><td>₪13.1</td><td>₪10.3</td><td>₪4.5</td><td><b>₪89.7</b> <span style="color:#16803c">−10.3%</span></td><td>82 days</td><td><span class="pill y">sample under review</span></td><td><span class="btn">Select</span></td></tr></table></div>
<div class="grid" style="grid-template-columns:1fr 1fr 1fr;margin-top:20px">
<div class="card"><div class="k">Factory A payment terms</div><b style="display:block;margin:8px 0 4px;font-size:16px">20% advance, balance by letter of credit</b><div class="n">Deferral for you — on your bank’s terms</div></div>
<div class="card"><div class="k">Quality control</div><b style="display:block;margin:8px 0 4px;font-size:16px">Batch inspection before shipment</b><div class="n">Defects stay at the factory; re-inspection is paid by the factory</div></div>
<div class="card" style="display:flex;align-items:center;justify-content:center"><span class="btn p" style="padding:15px 26px">Select best on full cost</span></div></div>""")

def step(n, t, d, c):
    col = {"g":"#16a34a","b":"#EA732D","s":"#c8d0dc"}[c]
    return f'<div style="text-align:center;flex:1"><div style="width:36px;height:36px;border-radius:50%;background:{col};color:#fff;font-weight:700;display:flex;align-items:center;justify-content:center;margin:0 auto 10px">{n}</div><b style="font-size:15px">{t}</b><div class="muted sm" style="margin-top:4px">{d}</div></div>'

S["s4-sdelka"] = shell("deals", "Procurement / Deals & delivery / <b>Deal MAG-1024</b>", "Magic AI procurement platform", f"""
<h1>Deal MAG-1024 · porcelain tile 60×60</h1><p class="sub">Factory A · 12,000 m² · full cost ₪1,036,800 · every step visible in one feed</p>
<div class="card" style="display:flex;padding:22px 10px;margin-bottom:20px">{step(1,"Factory contract","signed 04.12","g")}{step(2,"Financing","approved by bank, L/C opened","g")}{step(3,"Production","in progress · 60%","b")}{step(4,"Pre-shipment inspection","scheduled for 18.01","s")}{step(5,"Shipment and sea","—","s")}{step(6,"Customs","—","s")}{step(7,"Delivery to site","plan 12.03","s")}</div>
<div class="grid" style="grid-template-columns:1.2fr 1fr">
<div class="card"><b style="font-size:16px">Financing</b><table style="margin-top:12px"><tr><th>Bank</th><th>Advance</th><th>Deferral</th><th>Cost</th><th></th></tr>
<tr><td>Bank 1</td><td>20%</td><td>120 days</td><td>5.9% p.a.</td><td><span class="pill g">selected</span></td></tr><tr><td>Bank 2</td><td>30%</td><td>90 days</td><td>5.6% p.a.</td><td></td></tr><tr><td>Finance partner</td><td>10%</td><td>180 days</td><td>7.4% p.a.</td><td></td></tr></table>
<div class="muted sm" style="margin-top:10px">The credit decision is made by the bank in its own window. Money moves between you, the bank and the factory — not through Magic.</div></div>
<div class="card"><b style="font-size:16px">Deal documents</b><div style="line-height:2.1;margin:10px 0">✔ Supply contract · ✔ Proforma<br>✔ Bank package · ✔ Letter of credit<br>○ Inspection report · ○ Bill of lading<br>○ Customs declaration · ○ Acceptance certificate</div>
<div class="note">Magic AI will check the export documents against the letter of credit terms before they go to the bank.</div></div></div>""")

S["s5-schet"] = shell("exp", "Finance / Expenses & invoices / <b>Invoice C-118</b>", "Financial efficiency", f"""
<h1>Invoice C-118 · Beton Plus</h1><p class="sub">Building C · frame · received 09.01.2027 · due 20.01.2027</p>
<div class="grid" style="grid-template-columns:repeat(3,1fr);margin-bottom:20px">
{kpi("Invoiced amount","₪4,000,000","2,000 m³ × ₪2,000")}{kpi("Confirmed on site","₪3,400,000","1,700 m³ · site capture data")}
<div class="card" style="background:#fff5f5;border-color:#f3b9b9"><div class="k">For approval</div><div class="v" style="color:#b42318">₪600,000</div><div class="n">300 m³ above confirmed volume</div></div></div>
<div class="tbl"><table><tr><th>Check</th><th>What was compared</th><th>Result</th></tr>
<tr><td><b>Volume</b></td><td>Invoice 2,000 m³ ↔ site measurement 1,700 m³ (week 2)</td><td><span class="pill r">300 m³ mismatch</span></td></tr>
<tr><td><b>Unit price</b></td><td>₪2,000 / m³ ↔ contract No. 44/2026</td><td><span class="pill g">matches</span></td></tr>
<tr><td><b>Indexation</b></td><td>0% surcharge ↔ construction index change</td><td><span class="pill g">matches</span></td></tr>
<tr><td><b>Duplicate</b></td><td>Number, amount and payee ↔ paid invoices</td><td><span class="pill g">no duplicates</span></td></tr>
<tr><td><b>Allocation number</b></td><td>On the invoice ↔ tax authority check</td><td><span class="pill g">present</span></td></tr></table></div>
<div style="display:flex;gap:14px;align-items:center;margin-top:20px"><div class="note" style="flex:1">Proposal: pay the confirmed part ₪3,400,000 and ask the contractor for a certificate for the ₪600,000. You decide — every action is logged.</div><span class="btn">Request explanation</span><span class="btn">Reject</span><span class="btn ok">Approve ₪3.4M</span></div>""")

def pf(plan, fact, c):
    col = {"g":"#16a34a","o":"#d97706","r":"#dc2626"}[c]
    return f'<div style="position:relative;height:14px;background:#eef1f5;border-radius:7px"><div style="position:absolute;left:0;top:0;bottom:0;width:{fact}%;background:{col};border-radius:7px"></div><div style="position:absolute;left:0;top:-3px;bottom:-3px;width:{plan}%;border:2px dashed #94a0b5;border-radius:7px"></div></div>'

S["s6-plan-fakt"] = shell("plan", "Construction / <b>Plan vs actual</b>", "Construction monitoring", f"""
<h1>Construction plan vs actual · Park Riviera</h1><p class="sub">Actual — from site capture on 15.01.2027 · dashed — plan, fill — built</p>
<div class="tbl"><table><tr><th>Stage</th><th style="width:560px">Plan / actual</th><th>Plan</th><th>Actual</th><th>Deviation</th></tr>
<tr><td><b>Frame</b><div class="muted sm">Building C</div></td><td>{pf(100,100,"g")}</td><td>100%</td><td>100%</td><td><span class="pill g">on schedule</span></td></tr>
<tr><td><b>Facade</b><div class="muted sm">Building B</div></td><td>{pf(85,82,"o")}</td><td>85%</td><td>82%</td><td><span class="pill y">−3 days</span></td></tr>
<tr><td><b>MEP systems</b><div class="muted sm">Building B</div></td><td>{pf(70,68,"o")}</td><td>70%</td><td>68%</td><td><span class="pill y">budget +₪210K</span></td></tr>
<tr><td><b>Finishing</b><div class="muted sm">Building B</div></td><td>{pf(60,48,"r")}</td><td>60%</td><td>48%</td><td><span class="pill r">−14 days</span></td></tr>
<tr><td><b>Frame</b><div class="muted sm">Building C · floors 5–8</div></td><td>{pf(45,47,"g")}</td><td>45%</td><td>47%</td><td><span class="pill g">+2 days</span></td></tr>
<tr><td><b>Landscaping</b><div class="muted sm">Building A</div></td><td>{pf(100,100,"g")}</td><td>100%</td><td>100%</td><td><span class="pill g">handed over</span></td></tr></table></div>
<div class="grid" style="grid-template-columns:1.4fr 1fr;margin-top:20px">
<div class="card"><b style="font-size:16px">Building B finishing is 14 days behind</b><div class="muted" style="margin-top:8px">Forecast completion — 02.04 instead of 19.03. Under the current plan the porcelain tile will arrive 19 days before it is needed.</div></div>
<div class="card"><span class="btn p" style="display:block;margin-bottom:10px">Shift the delivery plan to the forecast</span><span class="btn" style="display:block">Notify the contractor</span></div></div>""")

S["s7-anomalii"] = shell("anom", "Management / <b>Anomaly center</b>", "Operating system", f"""
<h1>Anomaly center</h1><p class="sub">Everything AI found in sales, finance, procurement, construction and service. A person decides on each finding.</p>
<div class="grid" style="grid-template-columns:repeat(4,1fr);margin-bottom:20px">
{kpi("Findings in 90 days","12","3 critical")}<div class="card"><div class="k">Money at risk</div><div class="v" style="color:#b42318">₪951,700</div><div class="n">financial findings</div></div>
<div class="card"><div class="k">Confirmed by people</div><div class="v" style="color:#16803c">₪686,500</div><div class="n">basis for effect calculation</div></div>{kpi("Deadlines at risk","2","construction stages")}</div>
<div class="tbl"><table><tr><th>Urgency</th><th>Finding</th><th>Source</th><th>Amount / time</th><th>Proposed action</th><th></th></tr>
<tr><td><span class="pill r">Critical</span></td><td><b>Invoice above confirmed volume</b></td><td class="muted">Finance + construction</td><td><b>₪600,000</b></td><td>Pay the confirmed part</td><td><span class="btn" style="padding:8px 14px">Open</span></td></tr>
<tr><td><span class="pill r">Critical</span></td><td><b>Invoice E-2207 arrived twice</b></td><td class="muted">Finance</td><td><b>₪86,500</b></td><td>Stop the second payment</td><td><span class="btn" style="padding:8px 14px">Open</span></td></tr>
<tr><td><span class="pill r">Critical</span></td><td><b>Building B finishing is behind</b></td><td class="muted">Construction</td><td><b>14 days</b></td><td>Shift deliveries</td><td><span class="btn" style="padding:8px 14px">Open</span></td></tr>
<tr><td><span class="pill y">Important</span></td><td><b>Invoice price above pooled order</b></td><td class="muted">Finance + procurement</td><td><b>₪36,800</b></td><td>Into the next tender wave</td><td><span class="btn" style="padding:8px 14px">Open</span></td></tr>
<tr><td><span class="pill y">Important</span></td><td><b>Crew paid for a week without output</b></td><td class="muted">Finance + construction</td><td><b>₪18,400</b></td><td>Ask the site manager to explain</td><td><span class="btn" style="padding:8px 14px">Open</span></td></tr>
<tr><td><span class="pill y">Important</span></td><td><b>Repeating mixer tap defect, 5 apartments</b></td><td class="muted">Service + procurement</td><td><b>5 apartments</b></td><td>Claim to the factory</td><td><span class="btn" style="padding:8px 14px">Open</span></td></tr>
<tr><td><span class="pill y">Important</span></td><td><b>7 enquiries unanswered over 2 hours</b></td><td class="muted">Sales</td><td><b>7 buyers</b></td><td>Hand over to Magic AI</td><td><span class="btn" style="padding:8px 14px">Open</span></td></tr>
<tr><td><span class="pill s">Watch</span></td><td><b>Building C plasterboard: order date passed</b></td><td class="muted">Procurement</td><td><b>900 sheets</b></td><td>Urgent order</td><td><span class="btn" style="padding:8px 14px">Open</span></td></tr></table></div>""")

S["s8-vitrina"] = f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div style="width:1600px">
<div class="top" style="padding:0 40px"><div class="crumb" style="font-size:22px;color:#0e1424"><b>Demo Development</b> <span class="muted" style="font-weight:400">· Apartment fit-out</span></div><span class="chip">B2C storefront</span><span class="ex">EXAMPLE</span></div>
<div style="display:grid;grid-template-columns:1fr 575px;gap:28px;padding:30px 40px 60px">
<div><h1>Your apartment · Park Riviera, Building B, Apt. 27</h1><p class="sub">Everything for the apartment in one basket · goods travel in the developer’s shared factory batch</p>
<div class="tbl"><table><tr><th style="width:90px"></th><th>Product</th><th>Pooled-order price</th><th>Retail</th><th></th></tr>
""" + "".join(f'<tr><td><div style="width:56px;height:56px;border-radius:10px;background:#e3e8f0"></div></td><td><b>{a}</b><div class="muted sm">{b}</div></td><td><b>{c}</b></td><td class="muted"><s>{d}</s></td><td><span class="pill b">pooled order</span></td></tr>' for a,b,c,d in [
("Kitchen “Modern”, 3.2 m","MDF fronts, quartz worktop","₪21,400","₪26,900"),("Kitchen mixer tap","brass, pull-out spout","₪390","₪520"),("Porcelain tile 60×60","32 m², matte","₪2,750","₪3,400"),("Interior doors","4 pcs, white, with hardware","₪4,300","₪5,200"),("LED lights","14 pcs, 4000K","₪760","₪1,050")]) + """</table></div></div>
<div><div class="card" style="padding:24px"><div class="k">Total</div><div style="font-size:34px;font-weight:800;margin:8px 0 4px">₪29,600</div><b style="color:#16803c">saving ₪7,470 vs retail</b>
<div style="line-height:2;margin:16px 0">Delivery and installation — by key handover<br>Payment through a payment partner<br>Instalments — with a partner bank</div><span class="btn p" style="display:block;text-align:center">Place order</span></div>
<div class="note" style="margin-top:20px">Tip: the project architect recommends a hob for this kitchen from the same pooled order.</div></div></div></div></body></html>"""

S["s9-obrashcheniya"] = shell("enq", "Sales / <b>Enquiries</b>", "Apartment sales", """
<div class="grid" style="grid-template-columns:1fr 540px;align-items:start">
<div><h1>Enquiry feed</h1><p class="sub">All channels in one feed · <b>Forgotten: 7</b> · Archive in progress: 600 · Control group: 600</p>
<div class="tbl"><table><tr><th>Buyer</th><th>Channel</th><th>Request</th><th>Score</th><th>First response</th><th>Next step</th></tr>
<tr style="background:#f7f9fd"><td><b>Noa K.</b></td><td class="muted">Website · 22:40</td><td>4 rooms, up to ₪3.2M</td><td><b>92</b></td><td>Magic AI reply 0:04</td><td>Viewing Sun 11:00</td></tr>
<tr><td><b>David L.</b></td><td class="muted">WhatsApp</td><td>3 rooms, Building C</td><td><b>78</b></td><td>Manager reply 3 min</td><td>Awaiting selection</td></tr>
<tr><td><b>Miriam S.</b></td><td class="muted">Call, missed</td><td>2 rooms</td><td><b>64</b></td><td>WhatsApp after the call</td><td>Call back</td></tr>
<tr><td><b>Yossi A.</b></td><td class="muted">Archive · 8 months</td><td>4 rooms, declined on price</td><td><b>71</b></td><td>Archive reactivation</td><td>New apartment for sale</td></tr>
<tr><td><b>Anna R.</b></td><td class="muted">Instagram</td><td>Penthouse</td><td><b>55</b></td><td>Magic AI reply 0:06</td><td>Long nurture</td></tr></table></div></div>
<div class="card" style="padding:22px"><div class="k">Buyer card</div><div style="font-size:22px;font-weight:700;margin:6px 0">Noa K.</div><div class="muted">Website enquiry on Saturday, 22:40 · budget up to ₪3.2M</div>
<div style="margin:14px 0"><span class="pill g">purchase likelihood 92</span> <span class="pill b">deal probability 41%</span></div><div class="k" style="margin-bottom:8px">Conversation</div>
<div style="background:#eef1f6;border-radius:10px;padding:10px 12px;margin-bottom:8px">Magic AI: Good evening, Noa! I found three 4-room apartments within your budget. When would you like to see them?</div>
<div style="background:#dfe9fd;border-radius:10px;padding:10px 12px;margin:0 0 8px 40px">Noa: Sunday morning</div>
<div style="background:#eef1f6;border-radius:10px;padding:10px 12px;margin-bottom:12px">Magic AI: Booked for Sunday, 11:00, with manager Eli. I’ll remind you the day before and an hour before.</div>
<div class="note">Next step: at the viewing, offer a storage room and a mid-range kitchen — buyers in this segment choose them most often.</div></div></div>""")

S["s10-zhilec"] = shell("res", "Resident service / <b>Request 2291</b>", "Resident service", f"""
<div class="grid" style="grid-template-columns:1fr 570px;align-items:start">
<div><h1>Request 2291 · leak under the sink</h1><p class="sub">Building A, Apt. 14 · WhatsApp · Hebrew · received 15.01 08:12</p>
<div class="grid" style="grid-template-columns:repeat(3,1fr);margin-bottom:20px"><div class="card"><div class="k">Category</div><div class="v" style="font-size:22px">Warranty</div></div><div class="card"><div class="k">Priority</div><div class="v" style="font-size:22px;color:#b42318">High</div></div><div class="card"><div class="k">Contract deadline</div><div class="v" style="font-size:22px">by 16.01 12:00</div></div></div>
<div class="card"><b style="font-size:16px">Technician assignment</b><table style="margin-top:12px"><tr><th>Technician</th><th>Specialty</th><th>Workload</th><th>Next slot</th><th></th></tr>
<tr><td>Avi M.</td><td>plumbing</td><td>3 of 6</td><td>today 13:00</td><td><span class="btn ok" style="padding:7px 14px;font-size:14px">Assign</span></td></tr><tr><td>Omer T.</td><td>plumbing</td><td>5 of 6</td><td>today 17:30</td><td></td></tr></table>
<div class="muted sm" style="margin-top:10px">The resident will get the visit time in Hebrew right after assignment.</div></div></div>
<div><div class="card" style="background:#fff5f5;border-color:#f3b9b9;padding:22px"><div class="k">Warranty and quality</div><b style="display:block;font-size:17px;margin:8px 0">Repeating defect: kitchen mixer tap leaks</b><div>5 apartments in Building A · all taps from <b>Factory T-12</b>, delivered through procurement, batch 08/2026</div>
<span class="btn p" style="margin:14px 0 10px">Open a claim to the factory</span><div class="muted sm">Factory rating in the procurement platform lowered: defects 4.2% for this item.</div></div>
<div class="card" style="margin-top:20px"><div class="k">Service revenue this month</div><div class="v">₪18,450</div><div class="n">cleaning, furniture assembly, 14 maintenance subscriptions</div></div></div></div>""")

for k, h in S.items():
    open(os.path.join(OUT, k + ".html"), "w").write(h)
print(len(S))
