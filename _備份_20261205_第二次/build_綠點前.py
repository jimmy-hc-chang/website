# -*- coding: utf-8 -*-
"""產生個人網站四個頁面與 style.css（輸出到 out/）。"""
import json, re, shutil, sys
import diagrams, visits
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "out"
(OUT / "assets").mkdir(parents=True, exist_ok=True)
for f in (ROOT / "assets").iterdir():
    shutil.copy(f, OUT / "assets" / f.name)

P = json.load(open(ROOT / "papers.json", encoding="utf8"))

FIG = {  # 題目關鍵字 → (圖檔, 圖說)
    "The label travels": ("fig-tis.png", "How often green and digital technology labels appear across patent offices, and whether they move together."),
    "Spurious nodes": ("fig-son.png", "One institution as eleven nodes, and one ten-institution paper as forty-five ties."),
    "TACIT": ("fig-tacit.png", "TACIT keeps the model's draft, the researcher's decision and the codebook's origin."),
    "Green technology": ("fig-jsir.png", "The green technology innovation system framework used for the MCDM analysis."),
    "CATIA": ("fig-catia.png", "Four lines of CATIA patent technology identified in the analysis: automation, parametric design, moulds and secondary development."),
    "Convergence of technological": ("fig-jsr.png", "Institutional co-authorship network of Taiwan's intelligent technology research (VOSviewer)."),
    "When rankings become law": ("fig-rankings.png", "Episodes in which a university's output surged through a few authors also affiliated abroad."),
    "Auditing an OpenAlex-based": ("fig-leiden.png", "How much of the eligible literature the ranking leaves out, under three denominators."),
    "What does a “top 2%”": ("fig-top2.png", "Who would drop out of the list if assigned to their secondary subfield."),
    "The geography of geocoding failure": ("fig-geocoding.png", "Geocoding failure rate of affiliation strings, by country."),
    "Who counts as the university": ("fig-patent.png", "How Taiwanese universities' patent ranks move under different name-matching rules."),
    "Full coverage changes": ("fig-oa.png", "Hybrid open access share of Taiwanese articles by publisher, 2019–2026."),
    "Kinship, computation": ("fig-hakka.png", "The anonymized public version of the lineage platform: migration map and generation tree."),
}
SHORT = [  # 首頁圖像卡（依顯示順序）
    ("When rankings become law", "When rankings become law", "排名寫進法律"),
    ("Convergence of technological", "Taiwan's intelligent-technology ecosystem", "台灣智慧科技創新生態系"),
    ("Green technology", "What drives green-technology transformation", "綠色科技轉型的關鍵因素"),
    ("The label travels", "Same technology label, different meaning", "同一技術標籤，不同意義"),
    ("Who counts as the university", "Who counts as the university", "誰算是這所大學"),
    ("TACIT", "Auditable AI-assisted coding", "可稽核的 AI 輔助編碼"),
    ("What does a “top 2%”", "What a top-2% listing certifies", "前 2% 名單認證了什麼"),
    ("Auditing an OpenAlex-based", "What an open ranking leaves out", "開放排名漏掉了什麼"),
    ("Full coverage changes", "Who pays for open access", "開放取用由誰買單"),
]


def slug(t):
    return re.sub(r"[^a-z0-9]+", "-", t.lower())[:48].strip("-")


def fig_for(t):
    for k, v in FIG.items():
        if t.startswith(k):
            return v
    return None


NAV = [("index.html", "Home", "首頁"), ("papers.html", "Papers", "論文"), ("code.html", "Code &amp; data", "程式與資料"), ("teaching.html", "Teaching", "教學與產學"), ("visits.html", "Visits", "移地研究"), ("cv.html", "CV", "學經歷")]
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&family=Source+Sans+3:wght@400;600&family=Noto+Serif+TC:wght@500;700&family=Noto+Sans+TC:wght@400;500&display=swap">'
LD = '''<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Person","name":"Jimmy Hung-Chi Chang","alternateName":["Hung-Chi Chang","張弘佶"],
 "identifier":"https://orcid.org/0000-0002-1326-0675","sameAs":["https://orcid.org/0000-0002-1326-0675"],"image":"https://jimmy-hc-chang.github.io/website/assets/portrait-forum.jpg",
 "affiliation":{"@type":"CollegeOrUniversity","name":"National Yang Ming Chiao Tung University","department":"Institute of Management of Technology"},
 "email":"mailto:dddsss5419@gmail.com","knowsAbout":["technology management","innovation ecosystems","performance metrics","research evaluation","scientometrics","patent analysis","multi-criteria decision making"]}
</script>'''


import hashlib
CSS_VER = hashlib.md5((open(ROOT / "style.css", encoding="utf8").read() + __import__("code_page").CSS + __import__("diagrams").CSS + __import__("visits").CSS).encode()).hexdigest()[:8]

def page(fn, title, desc, body, hero=None):
    nav = "".join(f'<a href="{f}"{" aria-current=\"page\"" if f == fn else ""}>{e}<span lang="zh-Hant">{z}</span></a>' for f, e, z in NAV)
    top = hero or ""
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Jimmy Hung-Chi Chang">
<meta property="og:url" content="https://jimmy-hc-chang.github.io/website/{fn if fn != "index.html" else ""}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:image" content="https://jimmy-hc-chang.github.io/website/assets/og-cover.jpg?v=3"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Jimmy Hung-Chi Chang speaking at the Global TechMining Conference, Wuhan University">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="https://jimmy-hc-chang.github.io/website/assets/og-cover.jpg?v=3">
{FONTS}
<link rel="stylesheet" href="style.css?v={CSS_VER}">
{LD if fn == "index.html" else ""}
</head>
<body class="p-{fn[:-5]}">
<header class="bar"><div class="wrap bar-in">
  <a class="brand" href="index.html">Jimmy Hung-Chi Chang <span lang="zh-Hant">張弘佶</span></a>
  <nav aria-label="Pages">{nav}</nav>
</div></header>
{top}
<main>
{body}
</main>
<footer class="foot"><div class="wrap">
  <div><b>Jimmy Hung-Chi Chang</b> · <span lang="zh-Hant">張弘佶</span></div>
  <div><a href="https://orcid.org/0000-0002-1326-0675">ORCID 0000-0002-1326-0675</a> · <a href="mailto:dddsss5419@gmail.com">dddsss5419@gmail.com</a></div>
  <div class="muted">Earlier papers appear under the name Hung-Chi Chang.</div>
</div></footer>
</body>
</html>
'''


def banner(img, en, zh, intro_en, intro_zh, alt=""):
    return f'''<section class="hero page-hero"><div class="wrap hero-in"><div class="hero-text">
  <h1>{en} <span lang="zh-Hant">{zh}</span></h1>
  <p class="lede">{intro_en}</p><p class="lede zh" lang="zh-Hant">{intro_zh}</p></div>
  <figure class="hero-photo"><img src="assets/{img}" alt="{alt}"></figure>
</div></section>'''


# ---------------- 首頁 ----------------
hero = '''<section class="hero"><div class="wrap hero-in"><div class="hero-text">
  <p class="kicker">Technology management · Innovation strategy · Performance metrics</p>
  <h1>When metrics become rules,<br>organizations change.</h1>
  <p class="lede">I study how technology, policy and performance metrics reshape industries and institutions — from the innovation ecosystems of Taiwan's AI, biotech and green-technology sectors to the rankings and indicators that decide whose work is counted.</p>
  <p class="lede zh" lang="zh-Hant">我研究科技、政策與績效指標如何重塑產業與組織：從台灣 AI、生技與綠色科技的創新生態系，到決定誰的成果被計入的排名與指標。</p>
  <div class="cta"><a class="btn" href="papers.html">Papers 論文</a><a class="btn ghost" href="code.html">Code &amp; data 程式與資料</a><a class="btn ghost" href="teaching.html">Teaching 教學與產學</a></div>
</div>
  <figure class="hero-photo"><img src="assets/edinburgh-night.jpg" alt="Edinburgh at night, with the castle in fog"></figure>
</div></section>'''

cards = []
for k, en, zh in SHORT:
    for p in [q for q in P if q["t"].startswith(k)]:
            img = fig_for(p["t"])[0]
            cards.append(f'''<a class="figcard" href="papers.html#{slug(p["t"])}">
  <div class="fig"><img src="assets/{img}" alt="Figure from: {p["t"]}" loading="lazy"></div>
  <div class="cap"><b>{en}</b><span lang="zh-Hant">{zh}</span></div></a>''')
# ---------------- 研討會論文 ----------------
CONF = json.load(open(ROOT / "confs.json", encoding="utf8"))
def conf_item(r):
    a = html_escape(r["authors"]).replace("Hung-Chi Chang", "<b>Hung-Chi Chang</b>").replace("張弘佶", "<b>張弘佶</b>")
    tags = []
    if "first" in r["roles"]: tags.append('<span class="tag">First author 第一作者</span>')
    if "corr" in r["roles"]: tags.append('<span class="tag">Corresponding 通訊作者</span>')
    if r["pres"] == "poster": tags.append('<span class="tag">Poster 海報</span>')
    if r["pres"] == "online": tags.append('<span class="tag">Online 線上</span>')
    if r["award"]: tags.append('<span class="tag award">Best Paper Award 最佳論文獎</span>')
    mon = f'{r["mon"][:3]} ' if r["mon"] else ""
    return f'<li><span class="c-authors">{a}</span> ({mon}{r["year"]}). <span class="c-title">{html_escape(r["title"])}</span>. <span class="c-venue">{html_escape(r["venue"])}</span>. {"".join(tags)}</li>'
def html_escape(x):
    return x.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
years = sorted({r["year"] for r in CONF}, reverse=True)
conf_html = "".join(f'<h3 class="c-year">{y} <span>{sum(1 for r in CONF if r["year"]==y)}</span></h3><ol class="confs">' + "".join(conf_item(r) for r in CONF if r["year"]==y) + "</ol>" for y in years)
N_CONF = len(CONF); N_AWARD = sum(1 for r in CONF if r["award"])
AW_ROWS = "".join(f'<li><span class="tag award">Best Paper Award 最佳論文獎</span> <b>{html_escape(r["venue"])}</b>{(' <span lang="zh-Hant">中華民國科技管理學會年會</span>') if "Management of Technology" in r["venue"] else ""}, {r["year"]} — <span class="c-title">{html_escape(r["title"])}</span> ({html_escape(r["authors"]).replace("Hung-Chi Chang", "<b>Hung-Chi Chang</b>").replace("張弘佶", "<b>張弘佶</b>")})</li>' for r in sorted([r for r in CONF if r["award"]], key=lambda r: -r["year"]))

WP = json.load(open(ROOT / "wp.json", encoding="utf8"))
STAGE = {"Analysis in progress": "分析中", "Draft": "初稿", "Design complete": "設計完成", "First analysis complete": "第一輪分析完成", "Planned": "構想", "Revising for a new journal": "改寫轉投中"}
_WT = diagrams.wp_thumbs()
wp_rows = "".join(f'<tr><td class="wp-th">{_WT[i]}</td><td><span class="wp-en">{html_escape(w["t"])}</span><span class="wp-zh" lang="zh-Hant">{w["z"]}</span>{('<span class="wp-co">' + html_escape(w["a"]) + ' <span lang="zh-Hant">' + w["az"] + '</span></span>') if w.get("a") else ""}</td><td><i>{html_escape(w["j"])}</i></td><td class="wp-st"><span class="stg"><span>{w["s"]}</span><span lang="zh-Hant">{STAGE[w["s"]]}</span></span></td></tr>' for i, w in enumerate(WP) if w["s"] != "Planned")
UR = json.load(open(ROOT / "ur.json", encoding="utf8"))
def _ym(s):
    if not s: return "—"
    y,m=s.split("-"); return ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"][int(m)-1]+" "+y
_UT = diagrams.ur_thumbs()
def jline(u):
    s = f'<p class="ur-journal"><span class="jn">{html_escape(u["j"])}</span>'
    r = u.get("jcr")
    if r:
        s += f'<span class="jcr">JCR 2025 · JIF {r["jif"]}</span>'
        cats = [c for c in r["cats"] if c[0] == "Q1"] or r["cats"]
        for c in cats:
            q, en, zh, rk, ed = c[:5]; m = c[5] if len(c) > 5 else "JIF"
            s += f'<span class="jcat"><b class="q {q.lower()}">{q}</b> {html_escape(en)} <span lang="zh-Hant">{zh}</span> {('(' + html_escape(c[6]) + ')') if len(c) > 6 else f'({m} {rk}, {ed})'}</span>'
        if r.get("note"): s += f'<span class="jnote">{html_escape(r["note"])}</span>'
    return s + '</p>'
ur_rows = "".join(f'<li>{_UT[i]}<div><span class="ur-line l{u["line"]}">{diagrams.LINE_TAG[u["line"]]}</span><p class="ur-en">{html_escape(u["en"])}</p><p class="ur-zh" lang="zh-Hant">{u["zh"]}</p><p class="ur-meta"><span class="status">{u["st"]} · {u["stz"]}</span><span>{u["a"]}</span><span>Submitted 投稿 {_ym(u["sub"])}</span><span>External review 外審 {_ym(u["rev"]) if u["rev"] else "not yet 尚未"}</span></p>{jline(u)}</div></li>' for i, u in sorted(enumerate(UR), key=lambda x: x[1].get("ord", 99)))
N_WP = sum(1 for w in WP if w["s"] != "Planned")
N_UR = len(UR)
ED_ST = {"Editor seeking reviewers", "With editor", "Submitted"}
N_ED = sum(1 for u in UR if u["st"] in ED_ST)
N_INREV = N_UR - N_ED
N_Q1 = sum(1 for u in UR if u.get("jcr") and any(c[0] == "Q1" for c in u["jcr"]["cats"]))
N_EXT = sum(1 for u in UR if u.get("rev"))
N_REV = sum(1 for u in UR if u["st"].startswith("Revis") or "revision" in u["st"].lower())
N_PUB = sum(1 for p in P if 'class="status"' not in p["m"])
FEAT = next(q for q in P if q["t"].startswith("When rankings become law"))
home = f'''
<section class="statbar"><div class="wrap"><div class="stats-row">
  <!-- 數字在這裡改（2026-10-29） -->
  <a href="papers.html"><b>{N_PUB}</b><span>Published<br>已發表期刊論文</span></a>
  <a href="papers.html"><b>{N_INREV}</b><span>Under review<br>審查中稿件</span></a>
  <a href="papers.html"><b>{N_ED}</b><span>Submitted, with editor<br>已投稿・編輯處理中</span></a>
  <a href="papers.html#working-papers"><b>{N_WP}</b><span>In preparation<br>準備投稿稿件</span></a>
  <a href="papers.html#conferences"><b>{N_CONF}</b><span>Conference papers<br>研討會論文</span></a>
  <a href="papers.html#conferences"><b>{N_AWARD}</b><span>Best paper awards<br>最佳論文獎</span></a>
</div></div></section>

<section class="wrap featured withfig">
  <figure class="figure feat-fig">{diagrams.featured()}<figcaption><b>Schematic 示意圖.</b> Illustrative only, not data: universities just below a policy threshold move above it once output held through cross-border authors is counted. 僅為概念示意，非實際資料。</figcaption></figure>
  <div>
    <p class="kicker dark">Featured work in progress · 代表作（投稿中）</p>
    <h2>When rankings are written into law, a few authors can move a university across the line</h2>
    <p>Governments increasingly write university rankings into immigration and other policy thresholds. Tracing 20,492 universities from 2010 to 2025 and recomputing the Leiden Ranking, I show that output a university holds only through a few authors also affiliated abroad can move it across those thresholds — and that the counting rule decides how far. The paper was submitted to <i>Nature Human Behaviour</i> on 1 October 2026, sent for external review on 12 October and reviewed by three referees, whose reports were returned on 13 November 2026. Revised in light of their reports, it was submitted to the <i>Journal of Informetrics</i> on 22 November 2026 and is with the editor.</p>
    <p class="zh" lang="zh-Hant">各國把大學排名寫進移民與政策門檻。追蹤 2010–2025 年 20,492 所大學並重算萊頓排名後發現，少數跨國掛名作者就能讓大學跨過這些門檻，而計數規則決定移動幅度。本文於 2026 年 10 月 1 日投稿 Nature Human Behaviour，10 月 12 日送三位審稿人外審，11 月 13 日收到審查意見；依意見修改後，於 2026 年 11 月 22 日改投 Journal of Informetrics，目前編輯處理中。</p>
  </div>
</section>

<section class="wrap awards">
  <div class="sec-head"><h2>Awards <span lang="zh-Hant">獲獎</span></h2></div>
  <ul class="awlist">{AW_ROWS}
    <li><span class="tag award">Outstanding Teaching Assistant 優秀教學助理</span> <b>National Yang Ming Chiao Tung University</b>, 2023 — Management discussion class. <span lang="zh-Hant">陽明交大 Management 討論課。</span></li>
  </ul>
</section>

<section class="wrap awards">
  <div class="sec-head"><h2>Industry experience <span lang="zh-Hant">業界經驗</span></h2></div>
  <ul class="awlist">
    <li><b>Senior Engineer (tooling design), Jabil — Green Point Enterprises, Taichung (2014–2016)</b> — mold development, mold cooling-channel design, hardware and CNC milling. <span lang="zh-Hant">綠點高新科技股份有限公司（Jabil）資深工程師：模具開發、冷卻水路設計、五金與 CNC 銑削。</span></li>
    <li><b>System Application Engineer, Industrial Technology Research Institute (ITRI) (2023)</b> — placed at 聯騏技研股份有限公司 for hardware–software integration of access-control and smart-lock products. <span lang="zh-Hant">工研院電子與光電系統研究所培訓後派駐聯騏技研，負責門禁與智慧鎖軟硬體整合。</span></li>
    <li><b>Project Engineer, Leadertek Precision Inc. (律廷科技), Taichung (2009–2012)</b> — machining of ball screws and linear guideways in a cooperative-education programme. <span lang="zh-Hant">律廷科技建教合作專案工程師：滾珠螺桿與線性滑軌加工。</span></li>
  </ul>
  <p class="c-intro"><a href="teaching.html">More on teaching and industry →</a></p>
</section>

<section class="band"><div class="wrap">
  <div class="sec-head"><h2>Two lines of research <span lang="zh-Hant">兩條研究主軸</span></h2></div>
  <figure class="figure framework">{diagrams.framework_wide()}{diagrams.framework_tall()}<figcaption><b>Research framework (schematic) 研究架構示意圖.</b> Line 1 studies how firms, universities and governments build industries; Line 2 studies how their output is turned into indicators and rules — which in turn reshape their strategy. Labels on the arrows mark the choices I audit. 主軸一研究行動者如何建立產業；主軸二研究其產出如何被轉成指標與規則，並回頭改變行動者的策略。箭頭上標示的是我稽核的環節。</figcaption></figure>
  <div class="lines">
    <div class="line">
      <p class="kicker dark">Line 1 · 主軸一</p>
      <figure class="figure">{diagrams.line1()}<figcaption><b>Conceptual model (schematic) 概念模型示意.</b></figcaption></figure>
      <h3>Innovation ecosystems and technology strategy</h3>
      <p>How firms, universities and governments build new industries: transformation pathways in Taiwan's AI, biotech, medical-device and green-technology sectors; AI adoption in manufacturing; patent strategy; and multi-criteria decision analysis (AHP, MCDM) for policy and management choices. Most of my {N_CONF} conference papers, written with my advisor's team, belong here.</p>
      <p class="zh" lang="zh-Hant">企業、大學與政府如何建立新產業：台灣 AI、生技、醫材與綠色科技的轉型路徑、製造業導入 AI、專利佈局，以及用多準則決策（AHP、MCDM）支援政策與管理決策。我與指導教授團隊合著的 {N_CONF} 篇研討會論文多屬這條主軸。</p>
      <p class="line-papers">Published in Journal of Scientometric Research and 北商學報</p>
    </div>
    <div class="line">
      <p class="kicker dark">Line 2 · 主軸二</p>
      <figure class="figure">{diagrams.line2()}<figcaption><b>Conceptual model (schematic) 概念模型示意.</b></figcaption></figure>
      <h3>Performance metrics and evaluation systems</h3>
      <p>What happens when an indicator becomes a rule. Rankings written into law, citation lists turned into salary rules, and patent counts used to judge universities all create incentives; I measure how the construction of these metrics shapes the decisions of organizations and the people in them — a question of incentive design and governance as much as of data.</p>
      <p class="zh" lang="zh-Hant">當指標變成規則會發生什麼事。排名寫進法律、引用名單變成薪資規則、用專利數評比大學，都在製造誘因；我量測這些指標的建構方式如何影響組織與個人的決策——這既是資料問題，也是誘因設計與治理的問題。</p>
      <p class="line-papers">Eight sole-authored manuscripts under review or in revision</p>
    </div>
  </div>
</div></section>

<section class="wrap about">
  <figure class="portrait"><img src="assets/portrait-forum.jpg" alt="Jimmy Hung-Chi Chang speaking at a forum at Wuhan University"></figure>
  <div>
    <h2>About <span lang="zh-Hant">關於我</span></h2>
    <p>I am a PhD student at the Institute of Management of Technology, National Yang Ming Chiao Tung University, Taiwan. My research connects technology management with performance measurement: how innovation ecosystems and industries transform, and how the metrics used to steer organizations — rankings, citation lists, patent counts — shape their decisions. I work with full-population data (OpenAlex, patents, the CWTS Leiden Ranking Open Edition) and build my own analysis tools, including an AI-assisted qualitative coding application.</p>
    <p>Before research I worked in manufacturing as a senior engineer at Jabil (mold development and CNC machining), and during the PhD I was placed with a technology firm through an ITRI-run industry programme. I release the code and data behind each paper so that every result can be recomputed.</p>
    <p class="zh" lang="zh-Hant">國立陽明交通大學科技管理研究所博士生。我的研究連結科技管理與績效衡量：創新生態系與產業如何轉型，以及用來管理組織的指標（排名、引用名單、專利數）如何影響組織的決策。我使用完整母體資料（OpenAlex、專利、萊頓排名開放版），也自行開發分析工具，包括 AI 輔助質性編碼軟體。進入學術界前，我在綠點高新科技（Jabil）擔任模具開發與 CNC 加工資深工程師；博士期間參與工研院培訓的產業計畫，派駐科技公司實作。每篇論文都公開程式與資料，讓每個結果都能重算。</p>
    <p class="links"><a href="cv.html">CV 學經歷 →</a><a href="https://orcid.org/0000-0002-1326-0675">ORCID →</a></p>
  </div>
</section>

<section class="band"><div class="wrap">
  <div class="sec-head"><h2>Research visits <span lang="zh-Hant">移地研究</span></h2></div>
  <div class="places places4">
    <a class="place" href="visits.html#valencia"><img src="assets/valencia-lonja.jpg" alt="La Lonja de la Seda, València" loading="lazy"><figcaption><b>València</b> INGENIO (CSIC-UPV) · from 2027<span>西班牙・2027 年起　詳細 →</span></figcaption></a>
    <a class="place" href="visits.html#sydney"><img src="assets/sydney-opera.jpg" alt="Sydney Harbour at night" loading="lazy" style="object-position:center 60%"><figcaption><b>Sydney</b> University of Technology Sydney · 2026<span>澳洲・2026　詳細 →</span></figcaption></a>
    <a class="place" href="visits.html#edinburgh"><img src="assets/edinburgh-grassmarket.jpg" alt="Edinburgh Castle from the Grassmarket" loading="lazy"><figcaption><b>Edinburgh</b> Edinburgh Napier University · 2024<span>英國・2024　詳細 →</span></figcaption></a>
    <a class="place" href="visits.html#india"><img src="assets/v-ind-niper.jpg" alt="Presenting our project to students at NIPER Hyderabad" loading="lazy" style="object-position:28% center"><figcaption><b>Hyderabad</b> NIPER Hyderabad · 2023<span>印度・2023　詳細 →</span></figcaption></a>
  </div>
</div></section>

<section class="wrap talks">
  <div class="sec-head"><h2>Talks <span lang="zh-Hant">演講與研討會</span></h2></div>
  <div class="talkgrid">
    <figure class="talk big"><img src="assets/talk-gtm.jpg" alt="Speaking at the Global TechMining Conference, Wuhan University" loading="lazy"><figcaption><b>16th Global TechMining Conference</b> Wuhan University · May 2026</figcaption></figure>
    <figure class="talk tall"><img src="assets/talk-spain.jpg" alt="Presenting slides on the dynamics of systemic transformation" loading="lazy"><figcaption><b>Dynamics of systemic transformation</b> AI and biotechnology, compared</figcaption></figure>
  </div>
</section>

<section class="wrap feature teach">
  <div class="feature-img"><img src="assets/teaching.jpg" alt="Leading a hands-on soldering workshop" loading="lazy"></div>
  <div>
    <p class="kicker dark">Teaching · 教學</p>
    <h2>Hands-on, from the soldering iron to the citation database</h2>
    <p>I lead hands-on workshops, from soldering a beginner electronics kit step by step to running bibliometric and patent analyses. I also make my own video tutorials, slides and manuals for these methods and share them with junior members of the lab.</p>
    <p class="zh" lang="zh-Hant">我帶實作課程，從一步步焊好入門電子套件，到動手跑書目計量與專利分析；也自製這些方法的教學影片、操作簡報與手冊，提供實驗室學弟妹使用。</p>
    <p class="links"><a href="teaching.html">Teaching &amp; industry 教學與產學 →</a></p>
  </div>
</section>

<section class="band"><div class="wrap">
  <div class="sec-head"><h2>Along the way <span lang="zh-Hant">路上</span></h2></div>
  <div class="strip">
    <figure><img src="assets/barcelona.jpg" alt="Sagrada Família, Barcelona" loading="lazy"><figcaption>Barcelona</figcaption></figure>
    <figure><img src="assets/berlin.jpg" alt="Reichstag, Berlin" loading="lazy"><figcaption>Berlin</figcaption></figure>
    <figure><img src="assets/macau.jpg" alt="Old town, Macau" loading="lazy"><figcaption>Macau</figcaption></figure>
    <figure><img src="assets/edinburgh-castle.jpg" alt="Edinburgh Castle" loading="lazy"><figcaption>Edinburgh</figcaption></figure>
  </div>
</div></section>
'''

# ---------------- 論文頁 ----------------
def pub(p, published=False):
    f = fig_for(p["t"])
    links = "".join(f'<a class="chip" href="{u}">{l}</a>' for u, l in p["links"])
    img = f'<figure class="thumb"><img src="assets/{f[0]}" alt="{f[1]}" loading="lazy"><figcaption>{f[1]}</figcaption></figure>' if f else ""
    return f'''<article class="paper{' has-fig' if f else ''}" id="{slug(p["t"])}">
  {img}
  <div class="pbody"><h3>{p["t"]}</h3><p class="meta">{p["m"]}</p>
  {('<p class="en">'+p["e"]+'</p>') if p.get("e") else ""}
  <p class="zh" lang="zh-Hant">{p["z"]}</p><div class="chips">{links}</div></div>
</article>'''


papers = f'''<section class="wrap list">
  <h2 class="lbl">Published <span lang="zh-Hant">已發表</span></h2>
  {''.join(pub(p, True) for p in P if 'class="status"' not in p["m"])}
  <h2 class="lbl">Book chapter <span lang="zh-Hant">專書論文</span></h2>
  <article class="paper has-fig" id="book-smart-healthcare"><figure class="thumb"><img src="assets/fig-book-ch2.png" alt="Seven dimensions around a start-up: government, firms, universities and research institutes, hospitals, funders, incubators and accelerators, and support organizations" loading="lazy"><figcaption>圖2-1 新創公司的七大面向。資料來源：修改自《從荒漠到雨林：新創之島的關鍵 10 年》；轉載自本章。Figure 2-1 in the chapter.</figcaption></figure><div class="pbody"><h3>智慧醫療創新創業生態系 (Innovation and entrepreneurship ecosystems in smart healthcare)</h3>
  <p class="meta">陳詩欣、莊弘鈺、葉忠祐、<b>張弘佶</b>、杜雅菱 (2026). Chapter 2 in <i>智慧醫療整合照護</i> [Integrated smart healthcare]. Taipei: Wu-Nan (五南). ISBN 978-626-442-294-9.</p>
  <div class="coauth"><p class="en"><b>Co-authors</b></p><ul>
    <li>Shih-Hsin Chen — Professor, Institute of Management of Technology, National Yang Ming Chiao Tung University</li>
    <li>Hung-Yu Chuang — Associate Professor and Director, Graduate Institute of Technology, Innovation and Intellectual Property Management, National Chengchi University</li>
    <li>葉忠祐 — 組長, 創新育成中心, Technology Transfer and Incubation Center, National Health Research Institutes</li>
    <li>杜雅菱 — 創新育成中心, Technology Transfer and Incubation Center, National Health Research Institutes</li>
  </ul>
  <p class="zh" lang="zh-Hant"><b>合著作者</b></p><ul lang="zh-Hant">
    <li>陳詩欣（國立陽明交通大學科技管理研究所教授）</li>
    <li>莊弘鈺（國立政治大學科技管理與智慧財產研究所副教授兼所長）</li>
    <li>葉忠祐（國家衛生研究院技轉及育成中心創新育成中心組長）</li>
    <li>杜雅菱（國家衛生研究院技轉及育成中心創新育成中心）</li>
  </ul></div></div></article>
  <h2 class="lbl">Submitted manuscripts <span lang="zh-Hant">投稿中稿件</span></h2>
  <p class="c-intro">Titles are withheld until the manuscripts are published; they are listed from the most advanced stage (revised versions) to papers still with the editor; the journal and its Journal Citation Reports (JCR 2025) category, rank and quartile are listed for each (ranked by Journal Impact Factor, JIF, unless marked JCI, the Journal Citation Indicator).<br><span lang="zh-Hant">刊出前不公開題目；依進度排列，修改稿在前、仍在編輯處理中的在後；每篇列出投稿期刊及其 JCR 2025 的學科類別、排名與分區（除標示 JCI 者外，皆依期刊影響係數 JIF 排名）。</span></p>
  <ol class="urlist">{ur_rows}</ol>
  <h2 class="lbl" id="working-papers">Working papers <span lang="zh-Hant">準備投稿中</span></h2>
  <p class="c-intro">Papers in progress, with provisional titles and the journal each is being prepared for. Titles and targets may change.<br><span lang="zh-Hant">進行中的論文，題目為暫定，並列出預計投稿的期刊；題目與期刊都可能調整。</span></p>
  <table class="wptable"><thead><tr><th></th><th>Provisional title 暫定題目</th><th>Target journal 目標期刊</th><th>Stage 進度</th></tr></thead><tbody>{wp_rows}</tbody></table>
  <h2 class="lbl" id="conferences">Conference papers <span lang="zh-Hant">研討會論文</span></h2>
  <p class="c-intro">{N_CONF} papers presented at international and Taiwanese conferences since 2021, most with my advisor Shih-Hsin Chen and colleagues; {N_AWARD} received a best paper award.<br><span lang="zh-Hant">2021 年起於國內外研討會發表 {N_CONF} 篇論文，多與指導教授陳詩欣老師及研究團隊合著，其中 {N_AWARD} 篇獲最佳論文獎。</span></p>
  {conf_html}
</section>'''

# ---------------- 程式頁 ----------------
c = open(ROOT.parent / "code.html", encoding="utf8").read()
codes = re.findall(r'<li class="pub">(.*?)</li>', c, re.S)
code_cards = []
for it in codes:
    a = re.search(r'<a href="([^"]+)">(.*?)</a>', it, re.S)
    m = re.search(r'<div class="m">(.*?)</div>', it, re.S).group(1)
    code_cards.append(f'<a class="codecard" href="{a.group(1)}"><b>{a.group(2)}</b><span>{m}</span><em>Zenodo →</em></a>')
code = f'''<section class="wrap list">
  <p class="intro">Every archive holds the full pipeline from raw data to each number, table and figure in its paper, with a citable DOI.</p>
  <p class="intro zh" lang="zh-Hant">每份存檔都包含從原始資料到論文中每個數字、表格與圖的完整流程，並有可引用的 DOI。</p>
  <div class="codegrid">{''.join(code_cards)}</div>
</section>'''

import code_page
code = code_page.build(P, slug)

# ---------------- 學經歷頁 ----------------
dl = open(ROOT / "cv_dl.html", encoding="utf8").read()
cv = f'''<section class="wrap cvwrap">
  <div class="cvmain">{dl}</div>
  <aside class="cvside"><figure><img src="assets/office.jpg" alt="Jimmy Hung-Chi Chang beside a board of conference badges" loading="lazy">
  <figcaption>Badges from conferences, expos and the TEDx event I curated.<br><span lang="zh-Hant">歷年研討會、展會與我擔任策展人的 TEDx 名牌。</span></figcaption></figure></aside>
</section>'''


# ---------------- 教學與產學 ----------------
COURSES = [
    ("Business data analytics", "商業資料分析", "Working with large real-world datasets in Python and SQL, from cleaning to decision-ready indicators."),
    ("Technology and innovation management", "科技管理與創新", "Innovation systems and ecosystems, technology transfer, and how industries transform."),
    ("Strategic management", "策略管理", "Industry analysis and strategy, illustrated with Taiwan's AI, biotech and green-technology sectors."),
    ("AI applications in management", "AI 在管理上的應用", "Using language models responsibly in research and business work, with audit trails and human review."),
    ("Patent analytics and IP strategy", "專利分析與智財策略", "Patent search, landscaping and assignee matching for technology and competitor analysis."),
    ("Decision analysis (AHP and MCDM)", "決策分析（AHP 與多準則決策）", "Structuring management and policy choices with the analytic hierarchy process and related methods."),
    ("Production and operations management", "生產與作業管理", "Manufacturing processes, tooling and process engineering, and how automation and AI change production, drawing on my years as a mold-development and machining engineer."),
]
course_cards = "".join(f'<div class="course"><b>{en}</b><span lang="zh-Hant">{zh}</span><p>{d}</p></div>' for en, zh, d in COURSES)
teaching = f'''<section class="wrap list teachpage">
  <h2 class="lbl">Courses I am prepared to teach <span lang="zh-Hant">可授課程</span></h2>
  <p class="c-intro">Courses I can teach in English or Mandarin, drawing on my research and industry work.<br><span lang="zh-Hant">可以中文或英文授課，內容結合我的研究與業界經驗。</span></p>
  <div class="courses">{course_cards}</div>

  <h2 class="lbl">Teaching experience <span lang="zh-Hant">教學經驗</span></h2>
  <ul class="ind">
    <li><b>Teaching Assistant, National Yang Ming Chiao Tung University (2022–2024)</b> — Strategic Management; Technology Innovation Management: Theory and Practice; Intellectual Property Management and Practice; Business Model Innovation and Entrepreneurship Management in Practice; The Practice and Case Study of Biotechnology Industry Management; Research Methods for the Management of Technological Innovation and Entrepreneurship; Exploring Robotic and Artificial Intelligent Systems; Seminar on Technology Management.<br><span lang="zh-Hant">陽明交大八門管理與科技管理課程的教學助理（2022–2024）。</span></li>
    <li><b>Discussion-class tutor, Management (Feb–Jun 2023)</b> — awarded Outstanding Teaching Assistant.<br><span lang="zh-Hant">Management 討論課助教，獲陽明交大優秀教學助理。</span></li>
  </ul>

  <h2 class="lbl">Invited talks <span lang="zh-Hant">受邀演講</span></h2>
  <ul class="ind">
    <li><b>National Changhua University of Education, Department of Public Affairs and Civic Education (Nov 2025)</b> — instructor, 「科技教育融入實作：魔法棒智慧財產權跨域素養培育」: a hands-on workshop combining building an electronic wand with intellectual-property literacy.<br><span lang="zh-Hant">國立彰化師範大學公共事務與公民教育學系 114 年度精進師資素質與特色發展子計畫 8「科技教育融入實作：魔法棒智慧財產權跨域素養培育」講師。</span></li>
    <li><b>National Changhua University of Education, Department of Business Administration (Nov 2022)</b> — invited lecture on research methods for theses, in the course 「管理決策資訊系統」.<br><span lang="zh-Hant">國立彰化師範大學企業管理學系「管理決策資訊系統」課程演講：論文研究方法分享。</span></li>
  </ul>

  <h2 class="lbl">AI in teaching and research <span lang="zh-Hant">AI 融入教學與研究</span></h2>
  <div class="tgrid">
    <div><h3>TACIT</h3><p>An application I built with my advisor's lab for AI-assisted qualitative coding. The model drafts, the researcher decides, and every revision is kept, so students can see how an AI suggestion was checked and corrected. Models can run locally, so interview data need not leave the machine.</p><p class="zh" lang="zh-Hant">與實驗室共同開發的 AI 輔助質性編碼工具：模型先編初稿，由研究者決定，並保留每一次修改，讓學生看得到 AI 的建議如何被檢查與修正；模型可在本機執行，訪談資料不必離開電腦。</p><p class="links"><a href="code.html#tacit">Download TACIT →</a></p></div>
    <div><h3>Tutorials and manuals</h3><p>I make my own video tutorials, operation slides and manuals for bibliometric and patent analysis, and use them to train junior members of the lab.</p><p class="zh" lang="zh-Hant">自製書目計量與專利分析的教學影片、操作簡報與手冊，用來帶實驗室學弟妹上手。</p></div>
    <div><h3>Course design</h3><p>Each semester I help my advisor build and update course materials at the NYCU Institute of Management of Technology — syllabi, readings, weekly schedules and quality-assurance forms — including two new courses for spring 2027 on AI literacy for entrepreneurship and on entrepreneurship-ecosystem transformation.</p><p class="zh" lang="zh-Hant">每學期協助指導教授建置與更新陽明交大科技管理研究所的課程資料（課綱、書單、週次進度、品保表單），包括 115-2 新開的〈人工智慧素養導向之科技創新創業管理〉與〈科技創業生態系創新轉型〉。</p></div>
  </div>

  <div class="teachfigs">
  <figure class="teachfig"><img src="assets/teaching.jpg" alt="Leading a hands-on soldering workshop" loading="lazy"><figcaption>The electronic-wand and intellectual-property workshop, National Changhua University of Education, 2025. <span lang="zh-Hant">彰師大「魔法棒智慧財產權跨域素養培育」實作課程（2025）。</span></figcaption></figure>
  <figure class="teachfig"><img src="assets/talk-ncue-2022.jpg" alt="Online invited talk on research methods, shown to a classroom" loading="lazy"><figcaption>Invited talk on research methods (online), course 「管理決策資訊系統」, Department of Business Administration, National Changhua University of Education, November 2022. <span lang="zh-Hant">彰師大企管系「管理決策資訊系統」課程演講〈論文研究方法分享〉（線上，2022 年 11 月）。</span></figcaption></figure>
  </div>

  <h2 class="lbl">Industry experience <span lang="zh-Hant">業界與產學經驗</span></h2>
  <ul class="ind">
    <li><b>Senior Engineer (tooling design), Jabil — Green Point Enterprises, Taichung (2014–2016)</b> — mold development, mold cooling-channel design, hardware and CNC milling.<br><span lang="zh-Hant">綠點高新科技股份有限公司（Jabil）資深工程師：模具開發、冷卻水路設計、五金與 CNC 銑削。</span></li>
    <li><b>System Application Engineer, Industrial Technology Research Institute (ITRI), Electronic and Optoelectronic System Research Laboratories (2023)</b> — placed at 聯騏技研股份有限公司 for hardware–software integration of access-control and smart-lock products, under a Ministry of Economic Affairs semiconductor talent programme.<br><span lang="zh-Hant">經濟部工業局「半導體產學研共育人才實務能力精進計畫」：工研院培訓後派駐聯騏技研，負責門禁與智慧鎖軟硬體整合。</span></li>
    <li><b>Project Engineer, Leadertek Precision Inc. (律廷科技), Taichung (2009–2012)</b> — machining of ball screws and linear guideways in a cooperative-education programme.<br><span lang="zh-Hant">鼎仕機構 律廷科技 建教合作專案工程師：滾珠螺桿與線性滑軌加工。</span></li>
    <li><b>Industry–academia collaboration with 青滕國際 (2021–2023)</b> — during my MBA, with my advisor, a patent-landscape study for the company's secondary development of CATIA, carried out with its founder and general manager 許心俞; published in 北商學報 (2023).<br><span lang="zh-Hant">碩士班期間與指導教授執行的產學合作：為青滕國際（創辦人兼總經理許心俞）使用的 CATIA 二次開發做專利佈局分析，成果發表於《北商學報》。</span></li>
    <li><b>Curator, TEDx NCUE (2020–2021)</b> — curated and organized the event.<br><span lang="zh-Hant">TEDx NCUE 策展人。</span></li>
    <li><b>Assistant Editor, <i>Review of Global Management and Service Science</i> (2022–)</b><br><span lang="zh-Hant">期刊助理編輯。</span></li>
  </ul>

  <h2 class="lbl">International experience <span lang="zh-Hant">國際經驗</span></h2>
  <p>Visiting researcher at University of Technology Sydney (2026) and Edinburgh Napier University (2024); fieldwork in Hyderabad, India (2023); visiting scholar at INGENIO (CSIC-UPV), València, from January 2027 (<a href="visits.html">details</a>). I have given oral presentations in English at international conferences in the United States, the United Kingdom, Germany, the Netherlands, India, Spain and China.</p>
  <p class="zh" lang="zh-Hant">曾任 University of Technology Sydney（2026）與 Edinburgh Napier University（2024）訪問學者，2023 年赴印度海德拉巴田野研究，2027 年 1 月起赴西班牙 INGENIO (CSIC-UPV) 訪問（<a href="visits.html">詳見移地研究</a>）；曾赴美國、英國、德國、荷蘭、印度、西班牙與中國的國際研討會以英文口頭發表。</p>
</section>'''

pages = [
    ("index.html", "Jimmy Hung-Chi Chang", "Jimmy Hung-Chi Chang — scientometrics and the infrastructure of research evaluation.", home, hero),
    ("papers.html", "Papers — Jimmy Hung-Chi Chang", "Papers by Jimmy Hung-Chi Chang, with figures and open code.", papers, banner("edinburgh-ruins.jpg", "Papers", "論文", "Published work and manuscripts in review or revision, each with a Chinese summary, a figure and a link to its open code.", "已發表與審查、修改中的論文，每篇附中文簡介、一張圖，以及公開程式的連結。", "Ruins on Arthur’s Seat, Edinburgh")),
    ("code.html", "Code & data — Jimmy Hung-Chi Chang", "Open code and data archives on Zenodo.", code, banner("edinburgh-castle.jpg", "Code &amp; data", "程式與資料", "Five packages and 173 programs, all free to download under open licences.", "五個套件、173 支程式，全部以開放授權免費下載。", "Edinburgh Castle")),
    ("teaching.html", "Teaching & industry — Jimmy Hung-Chi Chang", "Teaching, AI in teaching, and industry experience of Jimmy Hung-Chi Chang.", teaching, banner("talk-spain.jpg", "Teaching &amp; industry", "教學與產學", "Courses I can teach, how I use AI in teaching, and my work in industry.", "可授課程、AI 融入教學，以及業界與產學經驗。", "Presenting at a seminar")),
    ("visits.html", "Research visits — Jimmy Hung-Chi Chang", "Research stays and fieldwork abroad: Sydney, Edinburgh, Hyderabad and València.", visits.BODY, banner("v-uts-ingenio.jpg", "Research visits", "移地研究", "Research stays and fieldwork in Australia, the United Kingdom, India and Spain, with the projects that funded them.", "在澳洲、英國、印度與西班牙的移地研究與田野訪談，以及支持這些行程的計畫。", "With colleagues at INGENIO, València")),
    ("cv.html", "CV — Jimmy Hung-Chi Chang", "CV of Jimmy Hung-Chi Chang.", cv, banner("sydney.jpg", "CV", "學經歷", "Education, research visits, industry experience and awards.", "學歷、訪問研究、業界經歷與獎項。", "St Mary’s Cathedral, Sydney")),
]
for fn, t, d, b, h in pages:
    (OUT / fn).write_text(page(fn, t, d, b, h), encoding="utf8")
(OUT / "style.css").write_text(open(ROOT / "style.css", encoding="utf8").read() + code_page.CSS + diagrams.CSS + visits.CSS, encoding="utf8")
print("built", [p[0] for p in pages])
