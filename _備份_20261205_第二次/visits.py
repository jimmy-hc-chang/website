# 移地研究頁（中英對照；內容取自各次移地研究報告）

def gal(items):
    return '<div class="vgal">' + "".join(
        f'<figure><img src="assets/{f}" alt="{en}" loading="lazy"><figcaption>{en}<br><span lang="zh-Hant">{zh}</span></figcaption></figure>'
        for f, en, zh in items) + '</div>'

def block(title_en, title_zh, meta_rows, en_paras, zh_paras, lists, photos=None, anchor=""):
    meta = "".join(f'<tr><th>{a}</th><td>{b}</td></tr>' for a, b in meta_rows)
    en = "".join(f"<p>{p}</p>" for p in en_paras)
    zh = "".join(f'<p lang="zh-Hant">{p}</p>' for p in zh_paras)
    ls = ""
    for head_en, head_zh, rows in lists:
        ls += f'<h4>{head_en} <span lang="zh-Hant">{head_zh}</span></h4><ul class="vlist">' + "".join(
            f'<li>{e}<br><span lang="zh-Hant">{z}</span></li>' for e, z in rows) + "</ul>"
    return f'''<article class="visit" id="{anchor}">
  <h2>{title_en}<span lang="zh-Hant">{title_zh}</span></h2>
  <table class="vmeta">{meta}</table>
  <div class="vtext"><div>{en}</div><div class="zh">{zh}</div></div>
  {ls}
  {gal(photos) if photos else ""}
</article>'''

VALENCIA = block(
    "València, Spain · from January 2027", "西班牙瓦倫西亞・2027 年 1 月起",
    [("Host 接待機構", "INGENIO (CSIC-UPV), Universitat Politècnica de València"),
     ("Hosts 接待教授", "Professor Jordi Molas-Gallart, Professor José David Barberá-Tomás, Professor Ismael Ràfols<br><span lang=\"zh-Hant\">Jordi Molas-Gallart 教授、José David Barberá-Tomás 教授、Ismael Ràfols 教授</span>"),
     ("Topic 研究主題", "Responsible innovation and transition governance in AI-enabled healthcare innovation ecosystems: Taiwan and Spain compared<br><span lang=\"zh-Hant\">人工智慧醫療創新生態系之負責任創新與轉型治理：臺灣與西班牙比較</span>"),
     ("Status 狀態", "Planned research stay 規劃中的移地研究")],
    ["The stay continues the Taiwan–Spain project that NYCU and INGENIO carry out together (see Sydney 2026 below). The plan is to extend the comparison of AI-enabled healthcare innovation systems from Taiwan to Spain, and to complete a paper co-authored with Professor Ismael Ràfols on whether AI-enabled research widens the gap between health research and global health needs."],
    ["延續陽明交大與 INGENIO 共同執行的臺灣—西班牙國際合作計畫（見下方 2026 雪梨一節），把 AI 醫療創新系統的比較從臺灣延伸到西班牙，並完成與 Ismael Ràfols 教授合著、探討 AI 是否拉大健康研究與全球健康需求落差的論文。"],
    [], None, "valencia")

SYDNEY = block(
    "Sydney, Australia · March–September 2026", "澳洲雪梨・2026 年 3 月至 9 月",
    [("Host 接待機構", "Australian Artificial Intelligence Institute (AAII), School of Computer Science, University of Technology Sydney"),
     ("Supervisor 指導教授", "Associate Professor Yi Zhang, Executive Editor of <i>Technological Forecasting and Social Change</i><br><span lang=\"zh-Hant\">張嶷副教授，<i>Technological Forecasting and Social Change</i> 執行編輯</span>"),
     ("Topic 研究主題", "Responsible innovation ecosystems of artificial intelligence<br><span lang=\"zh-Hant\">人工智慧負責任創新生態系</span>"),
     ("Funding 經費", "NYCU Higher Education Sprout Project — doctoral student overseas research grant (115DR003)<br><span lang=\"zh-Hant\">陽明交大高教深耕計畫選送博士生赴國外移地研究補助（案號 115DR003）</span>")],
    ["I joined Professor Yi Zhang's team at UTS, whose training is in algorithms and data engineering, to learn intelligent bibliometrics: processing papers and patents from many sources, identifying research topics and how they change, and combining this with network analysis of collaboration. I presented my research design at team meetings and received concrete advice on data cleaning, topic identification and presentation.",
     "Working alongside the UTS engineers, I built TACIT, a Python tool for LLM-assisted qualitative coding that keeps the codebook's origin, the model's draft and the researcher's decision. It is installable with <code>pip install tacit-qda</code>, has been used on more than 50 interviews in our team, and its paper is under review at SoftwareX.",
     "During the stay I presented 13 conference papers at seven international meetings, against a target of five, and travelled to Spain to carry out fieldwork for the NSTC–CSIC Taiwan–Spain project."],
    ["我加入雪梨科技大學張嶷副教授的研究團隊。團隊以演算法與資料工程為主，我在這裡學習智慧文獻計量：處理多來源的論文與專利資料、辨識研究主題及其演變，並結合社會網絡分析看機構間的合作結構。我在團隊會議報告研究設計，針對資料清理、主題辨識與結果呈現得到具體建議。",
     "與 UTS 工程背景的成員共事，我開發了質性編碼軟體 TACIT：以大型語言模型輔助編碼，同時保留編碼簿來源、模型初稿與研究者的判斷。可用 <code>pip install tacit-qda</code> 安裝，已用於研究團隊 50 場以上訪談，論文已投 SoftwareX 並送外審。",
     "移地研究期間在七場國際會議發表 13 篇論文（原訂 5 篇），並赴西班牙執行國科會與西班牙高等科學研究委員會（CSIC）的國際合作計畫。"],
    [("Conferences and workshops", "研討會與工作坊", [
        ("16th Global TechMining Conference, Wuhan University (May 2026) — two papers; 4th Young Scholars Forum on Scientometrics and S&amp;T Management", "第 16 屆 Global TechMining Conference（武漢大學，2026 年 5 月），發表 2 篇；第四屆科技計量與科技管理青年論壇"),
        ("ICBEM 2026, Chihlee University of Technology, New Taipei (May 2026) — one paper", "ICBEM 2026（致理科技大學，2026 年 5 月），發表 1 篇"),
        ("Industry Studies Association Annual Conference, Washington, D.C. (online, June 2026) — two papers, one with Professor Rider W. Foley", "Industry Studies Association 年會（美國華盛頓特區，線上，2026 年 6 月），發表 2 篇，其中 1 篇與 Rider W. Foley 教授合著"),
        ("Eu-SPRI Annual Conference, hosted by INGENIO at UPV, València (June 2026) — three papers", "Eu-SPRI 年會（INGENIO 主辦，瓦倫西亞理工大學，2026 年 6 月），發表 3 篇"),
        ("FLINS-ISKE 2026, UTS, Sydney (July 2026) — one paper", "FLINS-ISKE 2026（雪梨科技大學，2026 年 7 月），發表 1 篇"),
        ("<i>Technological Forecasting and Social Change</i> paper development workshop, Sydney (July 2026) — the editors' comments reshaped our paper on construct drift in innovation ecosystem research", "Technological Forecasting and Social Change 論文發展工作坊（雪梨，2026 年 7 月）：編輯群的意見讓我們改寫了創新生態系概念演變的論文")]),
     ("Fieldwork in Spain (NSTC–CSIC project)", "西班牙田野訪談（國科會—CSIC 國際合作計畫）", [
        ("Project: <i>AI-Enabled Healthcare Innovation: Systematic Transformation in Taiwan and Spain</i> (NSTC 115-2927-I-A49-514; PI Shih-Hsin Chen; Spanish partners at INGENIO: Professors Jordi Molas-Gallart, Ismael Ràfols and José David Barberá-Tomás), 2026–2027", "計畫：人工智慧驅動醫療科技創新：台灣與西班牙的系統創新轉型（國科會 115-2927-I-A49-514；主持人陳詩欣；西班牙方為 INGENIO 的 Jordi Molas-Gallart 教授、Ismael Ràfols 教授、José David Barberá-Tomás 教授），2026–2027"),
        ("Interviews in Barcelona, 17–19 June 2026, arranged by INGENIO: Agency for Health Quality and Assessment of Catalonia (AQuAS), Vall d'Hebron Institut de Recerca (VHIR), SIRIS Academic, and the Artificial Intelligence Research Institute (IIIA-CSIC) — on how AI enters clinical settings, how hospitals and research institutes cooperate, and the role of the public sector", "2026 年 6 月 17–19 日由 INGENIO 安排於巴塞隆納訪談 AQuAS（加泰隆尼亞衛生品質與評估署）、Vall d'Hebron 研究院（VHIR）、SIRIS Academic、IIIA-CSIC：AI 如何進入醫療場域、醫院與研究機構的合作模式，以及公部門的角色")])],
    [("v-uts-gtm.jpg", "Presenting at the Global TechMining Conference, Wuhan", "於武漢 Global TechMining Conference 發表"),
     ("v-uts-ingenio.jpg", "With colleagues at INGENIO (CSIC-UPV), València", "於瓦倫西亞 INGENIO (CSIC-UPV) 交流"),
     ("v-uts-vhir.jpg", "Interview at Vall d'Hebron Institut de Recerca, Barcelona", "巴塞隆納 Vall d'Hebron 研究院訪談"),
     ("v-uts-flins.jpg", "FLINS-ISKE 2026 at UTS, Sydney", "雪梨科技大學 FLINS-ISKE 2026")], "sydney")

INDIA = block(
    "Thiruvananthapuram and Hyderabad, India · October 2023", "印度特里凡德朗與海德拉巴・2023 年 10 月",
    [("Partner 合作機構", "National Institute of Pharmaceutical Education and Research (NIPER), Hyderabad"),
     ("Project 計畫", "建構創新生態系：印度與台灣製藥及醫療器材產業之啟示（NSTC 111-2923-H-A49-001-MY2, international cooperation project）<br>Building innovation ecosystems: lessons from the pharmaceutical and medical device industries of India and Taiwan <span class=\"sub\">[English rendering]</span>"),
     ("Dates 期間", "GLOBELICS 2023, 12–14 Oct; fieldwork in Hyderabad, 15–20 Oct 2023<br><span lang=\"zh-Hant\">GLOBELICS 2023：10 月 12–14 日；海德拉巴田野研究：10 月 15–20 日</span>")],
    ["At the GLOBELICS 2023 conference, held at the Gulati Institute of Finance and Taxation in Thiruvananthapuram, Kerala, I presented a paper on the industrial transformation of the pharmaceutical innovation systems of Taiwan and India, and co-presented a comparative paper with our Indian partner NIPER Hyderabad.",
     "The research team then spent five days in Hyderabad, India's pharmaceutical hub, interviewing institutes, incubators and firms across the city's innovation ecosystem. I also presented our project to NIPER students."],
    ["於喀拉拉邦特里凡德朗古拉蒂財政與稅收研究所舉行的 GLOBELICS 2023 國際研討會，發表臺灣與印度製藥創新系統產業轉型的論文，並與印度合作對象海德拉巴藥物研究所（NIPER）共同發表兩國製藥創新生態系的比較研究。",
     "會後研究團隊在印度製藥中心海德拉巴進行五天田野研究，訪談當地創新生態系中的研究機構、育成中心與企業；我也向 NIPER 學生介紹本團隊的研究計畫。"],
    [("Five days of interviews in Hyderabad", "海德拉巴五天訪談", [
        ("Day 1: NIPER Hyderabad (departments of chemistry and medical devices; BioNEST incubator) and Aizant Pharma", "第一天：海德拉巴藥物研究所（化學系、醫療器材系、BioNEST 育成中心）、Aizant Pharma"),
        ("Day 2: Paulse and the University of Hyderabad incubator", "第二天：Paulse 製藥、海德拉巴大學育成中心"),
        ("Day 3: Genome Valley, India's first life-sciences cluster — Curia, Laxai and Daicel", "第三天：印度第一個生命科學園區基因谷（Genome Valley）：Curia、Laxai、Daicel"),
        ("Day 4: Medical Devices Park, Hyderabad — medical device firms including Elvikon, Akriti and ARKA", "第四天：海德拉巴醫療器材科技園區：Elvikon、Akriti、ARKA 等醫材公司"),
        ("Day 5: T-Hub start-up centre and PathnSitu Biotechnologies", "第五天：新創基地 T-Hub、PathnSitu Biotechnologies")])],
    [("v-ind-niper.jpg", "Presenting our project to students at NIPER Hyderabad", "向 NIPER 學生介紹研究計畫"),
     ("v-ind-aizant.jpg", "Interview at Aizant Pharma", "Aizant Pharma 訪談"),
     ("v-ind-curia.jpg", "Group interview at Curia, Genome Valley", "基因谷 Curia 團體訪談"),
     ("v-ind-thub.jpg", "Interview at T-Hub", "T-Hub 訪談")], "india")

EDINBURGH = block(
    "Edinburgh, United Kingdom · June–September 2024", "英國愛丁堡・2024 年 6 月至 9 月",
    [("Host 接待機構", "Business School, Edinburgh Napier University"),
     ("Supervisor 指導教授", "Professor Luca Mora, Co-Editor-in-Chief of <i>Technological Forecasting and Social Change</i><br><span lang=\"zh-Hant\">Luca Mora 教授，<i>Technological Forecasting and Social Change</i> 主編</span>"),
     ("Topic 研究主題", "Innovation and entrepreneurship ecosystems of smart technology industries and their sustainable transition<br><span lang=\"zh-Hant\">智慧科技產業的創新與創業生態系及其永續轉型</span>"),
     ("Funding 經費", "NYCU Higher Education Sprout Project — doctoral student overseas research grant<br><span lang=\"zh-Hant\">陽明交大高教深耕計畫選送博士生赴國外移地研究補助</span>")],
    ["Using national and sectoral innovation systems as the framework, I combined scientometric mapping, social network analysis, expert questionnaires and elite interviews to trace how Edinburgh's smart technology ecosystem formed and how its actors pursue sustainable transition. Napier provided an office, and Professor Fabio Neves Da Rocha advised me on the research plan; I also took an online workshop on social network analysis methods.",
     "From Edinburgh I presented at six international conferences, in person and online."],
    ["以國家／產業創新系統為架構，結合科學計量、社會網絡分析、專家問卷與菁英訪談，探討愛丁堡智慧科技產業生態系如何形成，以及其中的行動者如何實踐永續轉型。納皮爾大學提供研究室，Fabio Neves Da Rocha 教授就研究計畫給予指導；期間並參加社會網絡分析方法的線上工作坊。",
     "以愛丁堡為基地，參加六場國際研討會（實體與線上）。"],
    [("Conferences", "研討會", [
        ("Sunbelt 2024 (INSNA), Heriot-Watt University, Edinburgh — two papers", "Sunbelt 2024 國際社會網絡分析會議（愛丁堡赫瑞瓦特大學），發表 2 篇"),
        ("4S/EASST Joint Meeting 2024, Amsterdam", "4S/EASST 聯合會議（荷蘭阿姆斯特丹）"),
        ("Global TechMining Conference 2024, Berlin — two papers", "Global TechMining Conference 2024（德國柏林），發表 2 篇"),
        ("International Conference on Science, Technology and Innovation Indicators (STI 2024), Berlin", "科學技術與創新指標國際會議 STI 2024（德國柏林）"),
        ("Industry Studies Association Annual Conference (online) and Asian Society for Innovation and Policy Conference (online)", "Industry Studies Association 年會（線上）、亞洲創新與政策研討會（線上）")])],
    [("v-edi-napier.jpg", "Edinburgh Napier University", "愛丁堡納皮爾大學"),
     ("v-edi-sunbelt.jpg", "Sunbelt 2024, Edinburgh", "Sunbelt 2024（愛丁堡）"),
     ("v-edi-poster.jpg", "Presenting at Sunbelt 2024", "於 Sunbelt 2024 發表"),
     ("v-edi-berlin.jpg", "Presenting at Global TechMining 2024, Berlin", "於柏林 Global TechMining 2024 發表")], "edinburgh")

BODY = f'''<section class="wrap list visits">
  <p class="c-intro">Research stays and fieldwork abroad, newest first. Each was funded by a university programme or a National Science and Technology Council project.<br><span lang="zh-Hant">國外移地研究與田野研究，依時間由近到遠排列；每一次都由學校計畫或國科會計畫支持。</span></p>
  <nav class="vnav"><a href="#valencia">València 2027</a><a href="#sydney">Sydney 2026</a><a href="#edinburgh">Edinburgh 2024</a><a href="#india">India 2023</a></nav>
  {VALENCIA}{SYDNEY}{EDINBURGH}{INDIA}
</section>'''

CSS = """
/* 移地研究頁 */
.places4{grid-template-columns:repeat(4,1fr)}a.place{display:block;color:inherit;text-decoration:none}a.place img{transition:transform .4s}a.place:hover img{transform:scale(1.04)}.place figcaption span{display:block;margin-top:6px;font-size:.82rem;color:#d8cfc2}
@media (max-width:900px){.places4{grid-template-columns:1fr 1fr}}@media (max-width:600px){.places4{grid-template-columns:1fr}}
.cv-note{color:var(--muted);font-size:.88rem;font-style:italic}
.visits .vnav{display:flex;flex-wrap:wrap;gap:8px;margin:6px 0 26px}
.visits .vnav a{border:1px solid var(--line);border-radius:999px;padding:5px 14px;font-size:.88rem;background:var(--paper)}
.visit{padding:26px 0 30px;border-top:1px solid var(--line)}
.visit h2{font-size:1.45rem;margin:0 0 14px}.visit h2 span{display:block;font-size:1rem;color:var(--muted);font-weight:500;margin-top:2px}
.vmeta{border-collapse:collapse;margin:0 0 16px;font-size:.92rem}
.vmeta th{text-align:left;vertical-align:top;white-space:nowrap;padding:4px 18px 4px 0;color:var(--muted);font-weight:500}
.vmeta td{padding:4px 0}
.vtext{display:grid;grid-template-columns:1fr 1fr;gap:28px}
.visit h4{margin:18px 0 6px;font-size:1rem}.visit h4 span{color:var(--muted);font-weight:500}
.vlist{margin:0 0 6px 1.1em;padding:0}.vlist li{margin:0 0 8px}.vlist li span{color:var(--muted)}
.vgal{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:18px}
.vgal figure{margin:0}.vgal img{width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:6px;display:block}
.vgal figcaption{font-size:.78rem;color:var(--muted);margin-top:5px;line-height:1.4}
.visit .sub{color:var(--muted);font-size:.85em}
.visitlink{display:block;position:relative;border-radius:8px;overflow:hidden;aspect-ratio:21/9;color:#fff;text-decoration:none}
.visitlink img{width:100%;height:100%;object-fit:cover;object-position:center 60%;transition:transform .4s}
.visitlink:hover img{transform:scale(1.03)}
.visitlink .ov{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:flex-end;padding:28px;background:linear-gradient(180deg,transparent 35%,rgba(15,13,11,.82))}
.visitlink .ov b{font:600 1.8rem var(--serif)}.visitlink .ov span{font-size:.98rem;color:#eee6da}
.visitlink .ov em{font-style:normal;margin-top:10px;font-size:.9rem;border-bottom:1px solid rgba(255,255,255,.6);width:fit-content}
@media (max-width:600px){nav a{padding:5px 7px;font-size:.84rem}}
@media (max-width:820px){.vtext{grid-template-columns:1fr;gap:6px}.vgal{grid-template-columns:1fr 1fr}.visitlink{aspect-ratio:4/3}.visitlink .ov b{font-size:1.4rem}}
"""
