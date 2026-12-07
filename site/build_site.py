#!/usr/bin/env python3
"""Render the static site from data/catalog.json into site/dist/."""
import html
import json
import pathlib
import re
import shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIST = ROOT / "site" / "dist"
DATA = json.loads((ROOT / "data" / "catalog.json").read_text(encoding="utf-8"))

SITE = "Awesome DeepSeek Harness"
BASE = "https://dominic789654.github.io/awesome-deepseek-harness"
REPO = DATA["repo"]


def esc(s):
    return html.escape(s or "", quote=True)


def slug(name):
    s = name.lower()
    s = s.replace("&", "and").replace("/", "-").replace("(", "").replace(")", "")
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s or "section"


def zh_name(name):
    return ZH_NAMES.get(name, name)


ZH_NAMES = {
    "Official Picks": "官方推荐",
    "Official": "官方",
    "Profiles & Patch Layers": "Profile 与 Patch 层",
    "Harnesses & Runtimes": "Harness 与运行时",
    "Security & Permissions": "安全与权限",
    "Session & Memory Management": "会话与记忆管理",
    "Cost & Usage Tracking": "成本与用量统计",
    "Channel / IM Bridges": "Channel / IM 桥接",
    "Plugin Marketplaces & Ecosystem": "插件市场与生态",
    "Visualization": "可视化",
    "Slides / PPT": "幻灯片 / PPT",
    "Documents & Export": "文档与导出",
    "Coding": "写代码",
    "Agents": "Agent",
    "Loops (Auto-Research, Self-Improve, etc.)": "循环（自动研究 / 自我改进等）",
    "MCP Servers": "MCP Server",
    "Tools & Integrations": "工具与集成",
    "Orchestrators & Aggregators": "编排器与聚合器",
    "UI / Clients": "UI / 客户端",
    "Skills": "Skill",
    "Resources": "资源",
}

CSS = """
:root{--bg:#0b0f14;--panel:#121821;--panel2:#0e141c;--text:#e6edf3;--muted:#8b98a5;--line:#1f2937;--brand:#4d6bfe;--brand2:#7c5cff;--ok:#2ea043;--warn:#d29922;--radius:14px}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:radial-gradient(1200px 600px at 70% -10%,rgba(77,107,254,.18),transparent 60%),var(--bg);color:var(--text);font:16px/1.6 ui-sans-serif,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,"PingFang SC","Hiragino Sans GB","Microsoft YaHei",sans-serif}
a{color:inherit;text-decoration:none}
.wrap{max-width:1120px;margin:0 auto;padding:0 22px}
header.top{position:sticky;top:0;z-index:20;background:rgba(11,15,20,.85);backdrop-filter:blur(12px);border-bottom:1px solid var(--line)}
.top .wrap{display:flex;align-items:center;gap:14px;height:60px}
.brand{display:flex;align-items:center;gap:10px;font-weight:700;letter-spacing:.2px}
.brand img{width:28px;height:28px;border-radius:8px}
.top nav{margin-left:auto;display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.btn{display:inline-flex;align-items:center;gap:7px;border:1px solid var(--line);background:var(--panel);color:var(--text);padding:8px 13px;border-radius:10px;font-size:14px;cursor:pointer}
.btn:hover{border-color:#31405a;background:#151d28}
.btn.primary{background:linear-gradient(135deg,var(--brand),var(--brand2));border:0;font-weight:600}
.btn.ghost{background:transparent}
.hero{padding:64px 0 38px}
.kicker{color:var(--brand);font-weight:600;letter-spacing:.08em;text-transform:uppercase;font-size:12px}
h1{font-size:clamp(30px,5vw,54px);line-height:1.08;margin:12px 0 14px;letter-spacing:-.02em}
h1 .grad{background:linear-gradient(120deg,#8fb0ff,#c3a6ff);-webkit-background-clip:text;background-clip:text;color:transparent}
.lede{color:#b7c2ce;max-width:760px;font-size:18px}
.lede b{color:#fff}
.stats{display:flex;gap:26px;flex-wrap:wrap;margin:26px 0 6px}
.stat{min-width:110px}.stat b{display:block;font-size:26px}.stat span{color:var(--muted);font-size:13px}
.search{display:flex;gap:10px;margin:28px 0 8px;max-width:720px}
.search input{flex:1;background:var(--panel);border:1px solid var(--line);color:var(--text);border-radius:12px;padding:14px 16px;font-size:16px;outline:none}
.search input:focus{border-color:#3b54a8;box-shadow:0 0 0 3px rgba(77,107,254,.15)}
.search .btn{padding:0 18px}
.section{padding:26px 0}
.section h2{font-size:22px;margin:0 0 6px;display:flex;align-items:center;gap:10px}
.section .sub{color:var(--muted);margin:0 0 18px;font-size:14px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(235px,1fr));gap:12px}
.card{background:linear-gradient(180deg,var(--panel),var(--panel2));border:1px solid var(--line);border-radius:var(--radius);padding:16px;display:flex;flex-direction:column;gap:6px;min-height:96px;transition:.15s}
.card:hover{border-color:#33415c;transform:translateY(-1px)}
.card .n{font-weight:650}.card .c{color:var(--muted);font-size:13px}.card .z{color:#66707d;font-size:12px}
.picks{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:12px}
.pick{background:linear-gradient(180deg,#151d2b,#101720);border:1px solid #26324a;border-radius:var(--radius);padding:16px}
.pick .tag{font-size:11px;color:#c3a6ff;border:1px solid #3c3160;padding:2px 7px;border-radius:99px;display:inline-block;margin-bottom:8px}
.pick p{color:#b7c2ce;font-size:14px;margin:6px 0 0}
.sponsor{border:1px dashed #33415c;border-radius:16px;padding:20px;background:rgba(77,107,254,.05);display:flex;gap:18px;align-items:center;flex-wrap:wrap}
.sponsor .t{flex:1;min-width:260px}.sponsor b{font-size:17px}.sponsor p{color:var(--muted);margin:4px 0 0;font-size:14px}
footer{border-top:1px solid var(--line);margin-top:44px;padding:26px 0 44px;color:var(--muted);font-size:14px}
footer .wrap{display:flex;gap:18px;flex-wrap:wrap;align-items:center}
.cat-head{padding:36px 0 8px}
.cat-head .crumb{color:var(--muted);font-size:14px}
.cat-head h1{font-size:clamp(26px,4vw,38px);margin:10px 0 6px}
.cat-head .meta{color:var(--muted)}
.tools{display:flex;gap:10px;margin:16px 0 8px;flex-wrap:wrap}
.filter{flex:1;min-width:240px;background:var(--panel);border:1px solid var(--line);color:var(--text);border-radius:10px;padding:11px 14px;font-size:15px;outline:none}
.list{display:flex;flex-direction:column;gap:10px;margin:18px 0 40px}
.item{background:var(--panel2);border:1px solid var(--line);border-radius:12px;padding:14px 16px}
.item .row{display:flex;gap:10px;align-items:baseline;flex-wrap:wrap}
.item .name{font-weight:650}
.item .stars{color:#e3b341;font-size:13px}
.item .host{color:#5f6b7a;font-size:12px}
.item p{margin:6px 0 0;color:#aeb9c5;font-size:14.5px}
.item .zh{margin:6px 0 0;color:#8b98a5;font-size:14px;display:none}
body.lang-zh .item p.en{display:none}
body.lang-zh .item p.zh{display:block}
.empty{color:var(--muted);padding:26px 0}
mark{background:rgba(77,107,254,.35);color:#fff;border-radius:3px}
#results{position:fixed;inset:0;background:rgba(5,8,12,.78);backdrop-filter:blur(6px);display:none;z-index:50;padding:80px 18px}
#results.on{display:block}
#results .box{max-width:820px;margin:0 auto;background:var(--panel);border:1px solid #2a3547;border-radius:16px;overflow:hidden;max-height:76vh;display:flex;flex-direction:column}
#results .hd{display:flex;gap:10px;padding:12px;border-bottom:1px solid var(--line)}
#results input{flex:1;background:#0b1119;border:1px solid var(--line);color:var(--text);border-radius:10px;padding:12px 14px;font-size:15px;outline:none}
#results .out{overflow:auto;padding:8px}
.res{padding:10px 12px;border-radius:9px;display:block}
.res:hover{background:#182231}
.res b{display:block;font-size:14.5px}.res span{color:var(--muted);font-size:12.5px;display:block;margin-top:2px}
.hint{color:#66707d;font-size:12px;padding:10px 12px}
@media(max-width:640px){.hero{padding:40px 0 26px}.stats{gap:18px}.top .wrap{height:auto;padding:10px 16px;flex-wrap:wrap}.top nav{margin-left:0}}
"""

JS = r"""
(function(){
  const $=s=>document.querySelector(s), $$=s=>document.querySelectorAll(s);
  const langBtn=$('#lang');
  const saved=localStorage.getItem('dsh-lang');
  if(saved==='zh'){document.body.classList.add('lang-zh');langBtn.textContent='EN'}
  langBtn&&langBtn.addEventListener('click',()=>{
    const zh=document.body.classList.toggle('lang-zh');
    localStorage.setItem('dsh-lang',zh?'zh':'en');
    langBtn.textContent=zh?'EN':'中文';
  });
  // category filter
  const filter=$('#filter');
  if(filter){
    filter.addEventListener('input',()=>{
      const q=filter.value.trim().toLowerCase();
      let n=0;
      $$('.item').forEach(el=>{
        const hit=!q||el.dataset.text.includes(q);
        el.style.display=hit?'':'none'; if(hit)n++;
      });
      const c=$('#shown'); if(c)c.textContent=n;
      const e=$('#empty'); if(e)e.style.display=n?'none':'block';
    });
  }
  // search overlay
  const overlay=$('#results'), input=$('#q'), out=$('#out');
  let index=null, loading=false;
  async function ensure(){
    if(index||loading)return; loading=true;
    const r=await fetch('SEARCH_JSON'); index=await r.json(); loading=false;
  }
  function open(q){
    overlay.classList.add('on'); input.focus(); input.value=q||'';
    ensure().then(()=>run(input.value));
  }
  function close(){overlay.classList.remove('on')}
  function run(q){
    if(!index){out.innerHTML='<div class="hint">Loading index…</div>';return}
    q=q.trim().toLowerCase();
    if(!q){out.innerHTML='<div class="hint">Type a plugin, a capability, or a category. Esc to close.</div>';return}
    const terms=q.split(/\s+/).slice(0,5);
    const res=[];
    for(const e of index){
      let score=0; const hay=e[4];
      for(const t of terms){const i=hay.indexOf(t); if(i<0){score=-1;break} score+= i===0?6:(hay[i-1]===' '?4:2)}
      if(score>0)res.push([score,e]);
    }
    res.sort((a,b)=>b[0]-a[0]);
    out.innerHTML=res.slice(0,30).map(([s,e])=>
      `<a class="res" href="${e[1]}" target="_blank" rel="noopener"><b>${esc(e[0])}</b><span>${esc(e[2])} · ${esc(e[3])}</span></a>`
    ).join('')||'<div class="hint">No match. Try a broader term.</div>';
  }
  function esc(s){return String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]))}
  document.addEventListener('keydown',e=>{
    if(e.key==='/'&&document.activeElement.tagName!=='INPUT'){e.preventDefault();open('')}
    if(e.key==='Escape')close();
  });
  document.querySelectorAll('[data-search]').forEach(b=>b.addEventListener('click',()=>open('')));
  const hero=$('#hero-q');
  if(hero){hero.addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();open(hero.value)}});}
  overlay&&overlay.addEventListener('click',e=>{if(e.target===overlay)close()});
  input&&input.addEventListener('input',()=>run(input.value));
})();
"""


def page(title, body, desc, canonical, extra_head=""):
    return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canonical}">
<link rel="icon" href="/awesome-deepseek-harness/assets/logo-256.png">
<link rel="stylesheet" href="/awesome-deepseek-harness/assets/style.css">
{extra_head}
</head><body>
<header class="top"><div class="wrap">
  <a class="brand" href="/awesome-deepseek-harness/"><img src="/awesome-deepseek-harness/assets/logo-256.png" alt=""> Awesome DSH</a>
  <nav>
    <button class="btn ghost" id="lang">中文</button>
    <button class="btn" data-search>Search <span style="color:#66707d">/</span></button>
    <a class="btn primary" href="{REPO}" target="_blank" rel="noopener">GitHub ★</a>
  </nav>
</div></header>
{body}
<footer><div class="wrap">
  <span>CC0 · community-maintained</span>
  <a href="{REPO}" target="_blank" rel="noopener">Contribute on GitHub</a>
  <a href="{REPO}/blob/main/CONTRIBUTING.md" target="_blank" rel="noopener">Submit a plugin</a>
  <a href="/awesome-deepseek-harness/sponsor.html">Sponsor</a>
</div></footer>
<div id="results"><div class="box"><div class="hd"><input id="q" placeholder="Search 10,201 entries…" autocomplete="off"><button class="btn" onclick="document.getElementById('results').classList.remove('on')">Esc</button></div><div class="out" id="out"></div></div></div>
<script src="/awesome-deepseek-harness/assets/app.js"></script>
</body></html>"""


def item_html(e):
    host = re.sub(r"^https?://(www\.)?", "", e["url"]).split("/")[0]
    stars = f'<span class="stars">★ {e["stars"]}</span>' if e.get("stars") else ""
    zh = f'<p class="zh">{esc(e.get("desc_zh") or "")}</p>' if e.get("desc_zh") else ""
    text = (e["name"] + " " + e["desc"] + " " + (e.get("desc_zh") or "")).lower()
    return (f'<div class="item" data-text="{esc(text)}"><div class="row">'
            f'<a class="name" href="{esc(e["url"])}" target="_blank" rel="noopener">{esc(e["name"])}</a>'
            f'{stars}<span class="host">{esc(host)}</span></div>'
            f'<p class="en">{esc(e["desc"])}</p>{zh}</div>')


def build():
    DIST.mkdir(parents=True, exist_ok=True)
    for name in ("index.html", "sponsor.html", "sitemap.xml", "robots.txt"):
        p = DIST / name
        if p.exists():
            p.unlink()
    for name in ("c", "assets"):
        p = DIST / name
        if p.is_dir():
            shutil.rmtree(p)
    (DIST / "assets").mkdir(parents=True, exist_ok=True)
    (DIST / "c").mkdir(exist_ok=True)
    (DIST / "assets" / "style.css").write_text(CSS, encoding="utf-8")
    (DIST / "assets" / "app.js").write_text(JS.replace("SEARCH_JSON", "/awesome-deepseek-harness/assets/search.json"), encoding="utf-8")
    shutil.copy(ROOT / "assets" / "logo-256.png", DIST / "assets" / "logo-256.png")

    stats = DATA["stats"]
    sections = DATA["sections"]
    picks = next((s for s in sections if s["name"] == "Official Picks"), {"entries": []})["entries"]
    digest_path = ROOT / "data" / "digest.json"
    digest = json.loads(digest_path.read_text(encoding="utf-8")) if digest_path.exists() else {"count": 0, "items": []}

    search = [[e["name"], e["url"], e["desc"][:120], zh_name(s["name"]), (e["name"] + " " + e["desc"]).lower()]
              for s in sections for e in s["entries"]]
    (DIST / "assets" / "search.json").write_text(json.dumps(search, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

    cards = "".join(
        f'<a class="card" href="/awesome-deepseek-harness/c/{slug(s["name"])}.html"><span class="n">{esc(s["name"])}</span>'
        f'<span class="c">{len(s["entries"]):,} entries</span><span class="z">{esc(zh_name(s["name"]))}</span></a>'
        for s in sections if s["name"] != "Official Picks"
    )
    pick_cards = "".join(
        f'<a class="pick" href="{esc(e["url"])}" target="_blank" rel="noopener"><span class="tag">Team pick</span>'
        f'<b>{esc(e["name"])}</b><p>{esc(e["desc"][:220])}</p></a>' for e in picks[:6]
    )
    new_cards = "".join(
        f'<a class="pick" href="{esc(i["url"])}" target="_blank" rel="noopener"><span class="tag">New · {esc(i["date"])}</span>'
        f'<b>{esc(i["name"])}</b><p>{esc(i["desc"][:180])}</p></a>' for i in digest["items"][:6]
    )
    body = f"""<main class="wrap">
<section class="hero">
  <div class="kicker">Model + Harness = Agent</div>
  <h1>Every plugin, skill and MCP server<br>for <span class="grad">DeepSeek Harness</span>.</h1>
  <p class="lede">A searchable index of <b>{stats['entries']:,}</b> community projects for DSH — visualization, slides, coding, agents, memory, loops and more. Curated, bilingual, updated daily.</p>
  <div class="stats">
    <div class="stat"><b>{stats['entries']:,}</b><span>entries</span></div>
    <div class="stat"><b>{stats['categories']}</b><span>categories</span></div>
    <div class="stat"><b>457</b><span>GitHub stars</span></div>
    <div class="stat"><b>daily</b><span>updates</span></div>
  </div>
  <div class="search"><input id="hero-q" placeholder="Search by name or capability — try “memory”, “slides”, “proxy”…" autocomplete="off"><button class="btn primary" data-search>Search</button></div>
</section>

<section class="section" id="new-this-week">
  <h2>🆕 New this week <span style="color:#66707d;font-size:14px;font-weight:400">({digest['count']})</span></h2>
  <p class="sub">Added in the last 7 days · <a href="/awesome-deepseek-harness/new.html" style="color:#9fb2ff">see all</a> · <a href="/awesome-deepseek-harness/feed.xml" style="color:#9fb2ff">RSS</a></p>
  <div class="picks">{new_cards}</div>
</section>

<section class="section">
  <h2>Official Picks</h2>
  <p class="sub">Recommended by the DeepSeek Harness team lead. Editorial, not sponsored.</p>
  <div class="picks">{pick_cards}</div>
</section>

<section class="section">
  <h2>Browse by category</h2>
  <p class="sub">{stats['categories']} categories · click to filter and search inside</p>
  <div class="grid">{cards}</div>
</section>

<section class="section">
  <div class="sponsor">
    <div class="t"><b>Reach developers building with DeepSeek Harness</b><p>Clearly-labelled placements in the README, category pages and search results. Audience: ~1.6k unique visitors/month, 457 stars, 96% of entries maintained bilingually.</p></div>
    <a class="btn" href="/awesome-deepseek-harness/sponsor.html">Rate card</a>
    <a class="btn ghost" href="mailto:dominic789654@gmail.com?subject=Sponsorship">Get in touch</a>
  </div>
</section>
</main>"""
    (DIST / "index.html").write_text(page(
        "Awesome DeepSeek Harness — 10,201 DSH plugins & skills",
        body,
        "Searchable index of 10,201 plugins, skills, MCP servers and UIs for DeepSeek Harness (DSH). Bilingual, curated, updated daily.",
        BASE + "/",
    ), encoding="utf-8")

    for s in sections:
        if s["name"] == "Official Picks":
            continue
        entries = sorted(s["entries"], key=lambda e: e["name"].lower())
        items = "".join(item_html(e) for e in entries)
        body = f"""<main class="wrap">
<div class="cat-head">
  <div class="crumb"><a href="/awesome-deepseek-harness/">Home</a> / {esc(s['name'])}</div>
  <h1>{esc(s['name'])}</h1>
  <div class="meta">{len(entries):,} entries · {esc(zh_name(s['name']))}</div>
  <div class="tools"><input class="filter" id="filter" placeholder="Filter in this category…"><button class="btn" data-search>Search all</button></div>
  <div class="meta"><span id="shown">{len(entries):,}</span> shown</div>
</div>
<div class="list">{items}</div>
<div class="empty" id="empty" style="display:none">No entry matches that filter.</div>
</main>"""
        (DIST / "c" / f"{slug(s['name'])}.html").write_text(page(
            f"{s['name']} — Awesome DeepSeek Harness",
            body,
            f"{len(entries):,} DeepSeek Harness projects in {s['name']}.",
            f"{BASE}/c/{slug(s['name'])}.html",
        ), encoding="utf-8")

    # sponsor page
    sponsor_body = """<main class="wrap"><div class="cat-head"><div class="crumb"><a href="/awesome-deepseek-harness/">Home</a> / Sponsor</div>
<h1>Sponsor the list</h1><div class="meta">Clearly labelled. No ranking influence.</div></div>
<div class="list">
<div class="item"><b>Top of README (EN + ZH)</b><p>Logo, 60-word line and a UTM link above the fold. One brand per category, per term. <b>$600/month</b>.</p></div>
<div class="item"><b>Category page + search result</b><p>A labelled card in one category page, e.g. Tools & Integrations. <b>$300/month</b>.</p></div>
<div class="item"><b>Both</b><p>README top plus category placement. <b>$750/month</b>; annual $6,000.</p></div>
<div class="item"><b>Rules</b><p>Every placement is marked "Sponsored". Sponsorship never changes ordering, inclusion or Official Picks. Payments by invoice; the list stays CC0.</p></div>
</div></main>"""
    (DIST / "sponsor.html").write_text(page("Sponsor — Awesome DeepSeek Harness", sponsor_body,
        "Sponsorship placements for the Awesome DeepSeek Harness list.", BASE + "/sponsor.html"), encoding="utf-8")

    # sitemap + robots
    urls = [BASE + "/", BASE + "/sponsor.html"] + [f"{BASE}/c/{slug(s['name'])}.html" for s in sections if s["name"] != "Official Picks"]
    sitemap = '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{u}</loc></url>" for u in urls) + "</urlset>"
    (DIST / "sitemap.xml").write_text(sitemap, encoding="utf-8")
    (DIST / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: " + BASE + "/sitemap.xml\n", encoding="utf-8")
    print("built", DIST, "pages:", 2 + len(sections) - 1)


if __name__ == "__main__":
    build()
