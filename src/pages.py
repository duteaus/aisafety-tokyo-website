"""Page bodies. Text is the existing content from aisafety-tokyo-demo.vercel.app, reorganized into the new About section."""
EMAIL = "contact@aisafety.tokyo"

def cta(h2, p, btn="Get in touch", href=f"mailto:{EMAIL}", show_mail=True):
    mail = f'<span class="mail">{EMAIL}</span>' if show_mail else ""
    return f'''<section class="cta"><div class="wrap">
<h2>{h2}</h2><p>{p}</p>
<a class="btn amber" href="{href}">{btn}</a>{mail}
</div></section>
'''

# ---------------------------------------------------------------- HOME
HOME_CSS = """
.hero{position:relative;height:100svh;min-height:600px;display:grid;place-items:center;text-align:center;color:#fff;overflow:hidden;isolation:isolate;background:#3b3935}
.hero>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 88%;z-index:-2}
.hero::before{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(180deg,rgba(32,30,26,.3),rgba(32,30,26,.04) 40%,rgba(32,30,26,0) 70%,rgba(20,18,15,.45))}
.hero .wrap{padding-top:88px;padding-bottom:12vh}
.ridge{display:none}
.hero h1{font:400 clamp(64px,8vw,104px)/1.1 "Zen Kaku Gothic New",var(--sans);letter-spacing:.14em;margin:0 0 clamp(20px,5vh,56px);padding-left:.14em}
.hero p{font-size:clamp(19px,2vw,25px);line-height:1.5;margin:0 auto clamp(28px,5vh,52px);max-width:24em;color:#fff}
.hero .btn{min-width:clamp(170px,14vw,190px);min-height:clamp(52px,4.4vw,58px);font-size:16.5px;font-weight:400;background:#f4f2ef}
"""
def home(ph):
    return '''<main>
<section class="hero"><img src="assets/hero.jpg" alt="Mount Fuji and Tokyo at sunset">
<div class="wrap">
<h1 lang="ja">ようこそ</h1>
<p>Artificial intelligence is here, and it’s changing our world. Let’s make sure we get it right.</p>
<a class="btn" href="mission.html">Learn More</a>
</div></section>
</main>
'''

# ---------------------------------------------------------------- MISSION
MISSION_CSS = """
.sectors{list-style:none;margin:0;padding:0}
.sectors li{padding:24px 0;border-top:1px solid var(--line);color:var(--mute)}
.sectors li:last-child{border-bottom:1px solid var(--line)}
.sectors b{display:flex;align-items:baseline;gap:12px;font-weight:500;font-size:21px;color:var(--ink);margin-bottom:6px}
.sectors b span{font:400 15px var(--jp);color:var(--accent)}
.gaps{display:grid;gap:20px}
.gap{position:relative;overflow:hidden;padding:30px 30px 28px;border-radius:20px;background:var(--card);border:1px solid var(--line)}
.gap::after{content:"無";position:absolute;right:18px;top:-6px;font:400 110px/1 var(--jp);color:var(--accent);opacity:.1}
.gap h3{font-size:24px}.gap p{color:var(--mute);margin:0}
.flow{list-style:none;margin:56px 0 0;padding:0;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));position:relative}
.flow::before{content:"";position:absolute;left:10%;right:10%;top:14px;height:2px;background:linear-gradient(90deg,rgba(255,255,255,.3),var(--amber))}
.flow li{position:relative;text-align:center;padding:0 10px}
.flow li::before{content:"";display:block;width:30px;height:30px;margin:0 auto 16px;border-radius:50%;background:#3f3d38;border:2px solid var(--amber)}
.flow li:first-child::before{border-style:dashed;border-color:rgba(255,255,255,.55)}
.flow li:last-child::before{background:var(--amber);box-shadow:0 0 26px var(--amber)}
.flow i{display:block;font:400 14px var(--jp);font-style:normal;color:var(--amber);margin-bottom:4px}
.flow b{display:block;font-weight:500;font-size:19px;color:#fff}
.flow small{display:block;color:rgba(241,236,228,.72);font-size:14px;line-height:1.45;margin-top:6px}
@media (max-width:760px){.flow{grid-template-columns:minmax(0,1fr);gap:26px}.flow::before{left:14px;right:auto;top:14px;bottom:14px;width:2px;height:auto;background:linear-gradient(180deg,rgba(255,255,255,.3),var(--amber))}.flow li{text-align:left;padding-left:50px}.flow li::before{position:absolute;left:0;top:0;margin:0}}
.pillars{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:clamp(18px,3vw,32px);row-gap:0;margin-top:44px}
@media (max-width:860px){.pillars{grid-template-columns:minmax(0,1fr)}.pillar{margin-bottom:20px}}
.pillar{display:grid;grid-row:span 5;grid-template-rows:subgrid;align-content:start;position:relative;overflow:hidden;background:var(--card);border:1px solid var(--line);border-radius:22px;padding:clamp(24px,3.4vw,42px)}
.pillar .glyph{position:absolute;right:22px;top:14px;font:400 clamp(90px,10vw,130px)/1 var(--jp);color:var(--accent);opacity:.13}
.pillar .eye{margin-bottom:8px}
.pillar h3{font-size:clamp(24px,2.4vw,30px)}
.pillar>p{color:var(--mute);max-width:44ch}
.pillar ul{list-style:none;margin:10px 0 0;padding:0}
.pillar li{padding:16px 0;border-top:1px solid var(--line);color:var(--mute);font-size:16px}
.pillar li b{display:block;color:var(--ink);font-weight:500;font-size:17px;margin-bottom:2px}
.pillar .map{justify-self:start;align-self:end;margin-top:22px}
.rail{list-style:none;margin:60px 0 0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:28px;position:relative}
.rail::before{content:"";position:absolute;left:0;right:0;top:10px;height:2px;background:linear-gradient(90deg,rgba(255,255,255,.25),var(--amber) 40%,var(--ember))}
.rail li{position:relative;padding-top:44px}
.rail li::before{content:"";position:absolute;left:0;top:0;width:22px;height:22px;border-radius:50%;background:#f1ece4;border:5px solid var(--amber);box-sizing:border-box}
.rail .tag{font-size:14px;color:var(--amber)}
.rail .num{font-size:clamp(36px,3.6vw,48px);font-weight:500;color:#fff;line-height:1;margin:12px 0 4px}
.rail .unit{display:block;font-size:14px;color:rgba(241,236,228,.66);margin-bottom:16px}
.rail h3{color:#fff}
.rail p{font-size:15.5px}
@media (max-width:980px){.rail{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:44px}.rail::before{display:none}.rail li{border-top:2px solid rgba(236,160,91,.6);padding-top:34px}.rail li::before{top:-12px}}
@media (max-width:560px){.rail{grid-template-columns:minmax(0,1fr)}}
.band-head{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:clamp(28px,5vw,80px);align-items:end}
@media (max-width:860px){.band-head{grid-template-columns:minmax(0,1fr)}}
"""
def mission(ph):
    return ph("Our mission", "", "使命", "Learn. Connect.<br><span class=\"nw\">AI safety from Japan.</span>",
              "We are a community working to get academics, students, and professionals in Japan thinking about and working in AI safety — helping people learn and connect, building what a national field needs to take root.",
              '<div class="chips"><span>100+ seminars since 2023</span><span>Bridging technical &amp; policy</span><span>Based in central Tokyo</span></div>') + '''<main>
<section class="sec"><div class="wrap two">
<div>
<p class="eye">Context <span lang="ja">背景</span></p>
<h2>A field at an inflection point.</h2>
<p class="big-lead">Awareness of advanced AI — and of its safety risks — has risen sharply across the Japanese public and policy world. But national attention has concentrated almost entirely on <strong>integration</strong>: putting AI to beneficial use, rather than building the capacity to make it safe.</p>
<p>The result is a landscape with real momentum but a thin safety core. The people, institutions, and resources exist — they are simply scattered, and rarely pointed at frontier safety work.</p>
</div>
<ul class="sectors">
<li><b>Government <span lang="ja">政府</span></b>Japan's AI Safety Institute focuses on benchmarks and evaluations, allocating much of the work to research-consulting firms — strong on real-world business conditions, still building depth in safety research.</li>
<li><b>Industry <span lang="ja">産業</span></b>Companies and startups are shipping AI products with an immediate need for technical, legal, and security measures — but little in-house safety context to draw on.</li>
<li><b>Academia <span lang="ja">学術</span></b>Research centers on AI for science. Awareness of frontline AI safety research remains low, with few channels into the international field.</li>
</ul>
</div></section>

<section class="sec alt"><div class="wrap two">
<div>
<p class="eye">The gap <span lang="ja">課題</span></p>
<h2>A world-class talent base — almost none of it aimed at AI safety.</h2>
<p>Japan produces a deep, world-class engineering and research base. Yet global capacity in technical AI safety and governance remains critically limited, and virtually none of this top-percentile talent is funneled toward it.</p>
<p>The talent flows almost entirely into traditional roles — not for lack of ability, but because the <strong>context and infrastructure</strong> to apply those skills to AI safety simply do not yet exist locally. Where the field does exist, it is fragmented: capable people and organizations working in isolation, unaware of one another.</p>
</div>
<div class="gaps">
<div class="gap"><h3>No coordination</h3><p>Government, industry, and academia rarely meet across the technical–policy divide.</p></div>
<div class="gap"><h3>No home</h3><p>No shared institution exists to turn latent talent into sustained safety contribution.</p></div>
<div class="gap"><h3>No pathway</h3><p>Researchers and engineers have no clear route into AI safety — no local training, mentorship, or roles to move into.</p></div>
</div>
</div></section>

<section class="sec band"><div class="wrap">
<p class="eye">Theory of change <span lang="ja">変化の理論</span></p>
<h2>From fragmentation to a coherent community.</h2>
<p class="big-lead">Today Japan's AI safety landscape is fragmented — talented people, organizations, and resources exist, but they are scattered and disconnected. Our work is to weave them into a coherent community: one where people can learn from each other, communicate across the technical and policy divide, and collaborate on problems too large for any individual or organization alone. Each seminar, conference, and program is a thread in that fabric.</p>
<ol class="flow">
<li><i lang="ja">点在</i><b>Scattered</b><small>People, organizations, and resources exist but are disconnected</small></li>
<li><i lang="ja">学ぶ</i><b>Learn</b><small>From each other</small></li>
<li><i lang="ja">伝える</i><b>Communicate</b><small>Across the technical and policy divide</small></li>
<li><i lang="ja">協働</i><b>Collaborate</b><small>On problems too large for any one organization</small></li>
<li><i lang="ja">共同体</i><b>Coherent community</b><small>Each seminar, conference, and program a thread in the fabric</small></li>
</ol>
</div></section>

<section class="sec"><div class="wrap">
<p class="eye">What we do <span lang="ja">活動</span></p>
<h2>Two pillars: capacity building &amp; community building</h2>
<p class="big-lead">Since 2023 we have run a sustained, technically serious seminar series out of central Tokyo — over one hundred sessions, each built around a single paper, report, or policy question. Around that core, our work falls into two pillars.</p>
<div class="pillars">
<article class="pillar"><span class="glyph" lang="ja" aria-hidden="true">学</span>
<p class="eye">Pillar I <span lang="ja">学ぶ</span></p>
<h3>Capacity building</h3>
<p>Help researchers, engineers, and policy professionals build the skills to contribute to AI safety — from foundational courses to hands-on training and mentored projects.</p>
<ul>
<li><b>Monthly seminar series</b>Paper-by-paper study sessions spanning interpretability, alignment, capabilities forecasting, and AI governance.</li>
<li><b>TARA Tokyo</b>The Technical Alignment Research Accelerator, bringing structured, hands-on safety training to Tokyo.</li>
<li><b>Foundational courses</b>Training programs such as BlueDot Impact courses, executive seminars, cybersecurity bootcamps, AI safety hackathons, etc.</li>
<li><b>Incubator program</b>Mentorship and support for researchers transitioning into AI safety research.</li>
</ul>
<a class="arrow map" href="technical.html">Explore AI Safety Tokyo’s training programs</a>
</article>
<article class="pillar"><span class="glyph" lang="ja" aria-hidden="true">繋</span>
<p class="eye">Pillar II <span lang="ja">繋ぐ</span></p>
<h3>Community building</h3>
<p>Weaving researchers, institutions, and decision-makers into one ecosystem — across the technical–policy divide, and across borders.</p>
<ul>
<li><b>Universities</b>Helping build AI safety coursework, curricula, and research capacity at Japanese institutions.</li>
<li><b>International conferences</b>Organizing annual conferences, connecting Japan-based researchers with leading groups abroad.</li>
<li><b>Governments &amp; policy makers</b>Engaging policymakers with the international network of AI alignment researchers.</li>
<li><b>Embassies &amp; AISIs</b>Co-organizing the 2026 International AI Safety Report Briefing and Panel Discussion with British Embassy Tokyo and the UK AI Security Institute.</li>
</ul>
<a class="arrow map" href="https://aisafety-com-jp.vercel.app/map">Explore Japan’s AI safety community map</a>
</article>
</div>
</div></section>

<section class="sec band"><div class="wrap">
<div class="band-head">
<div><p class="eye">Where we're going <span lang="ja">展望</span></p>
<h2>Scaling up, connecting the pieces.</h2></div>
<p>After operating as an all-volunteer organization since January 2023, our next step is to build a professionally staffed organization and expand our learning &amp; partnership programs.</p>
</div>
<ol class="rail">
<li><span class="tag">Learning</span><div class="num">Monthly</div><span class="unit">seminars continue</span><h3>Scale practical education and training</h3><p>Continue monthly seminars, expand TARA &amp; BlueDot Impact programs, alongside new programs for AI cybersecurity.</p></li>
<li><span class="tag">Projects</span><div class="num">20</div><span class="unit">fellows, with 8 mentors</span><h3>Turn learners into contributors</h3><p>Run a four-month incubator for 20 fellows in project teams, supported by eight mentors across technical safety, governance and policy, and communications. Weekly sessions and a speaker series lead to a final showcase.</p></li>
<li><span class="tag">Community</span><div class="num">~100</div><span class="unit">at a one-day conference</span><h3>Create more ways to connect</h3><p>Launch evening meetups with curated talks and structured networking. Convene a one-day conference bringing together ~100 researchers, policymakers, lawyers, and engineers.</p></li>
<li><span class="tag">Partnerships</span><div class="num">Embassies</div><span class="unit">briefing series</span><h3>Connect policy and practice</h3><p>Develop a briefing series to inform policymakers and ambassadors on AI safety progress, while deepening partnerships across universities, governments, embassies, and industry.</p></li>
</ol>
</div></section>
''' + cta("The window is narrow. Join us.", "Whether you are a researcher, a professional considering a pivot, a domain expert, or a funder, there is a role for you in shaping how transformative AI develops — from Japan.") + "</main>\n"

# ---------------------------------------------------------------- TEAM
BOARD = [
    ("Kazuki Kimura", "KK", "Representative Director", "Research Lead, Citadel AI · Community Lead, ALIGN",
     "Previously on the International Affairs team at the Japan AI Safety Institute, Kazuki now leads research at Citadel AI, working with Japan AISI on AI testing and evaluation. He brought the TARA technical AI safety accelerator to Tokyo and ran its first cohort, and facilitates Japanese-language BlueDot Impact courses.",
     "https://www.linkedin.com/in/kazuki-kimura-24b517100/"),
    ("Esa Koskinen", "EK", "Director", "Full Stack Engineer, Reaktor Japan",
     "A Finnish software engineer with 20+ years of experience, based in Tokyo and fluent in Japanese. One of AI Safety Tokyo’s most consistent members, Esa brings a practitioner’s perspective on how safety research translates into deployable systems.", None),
    ("Harold Godsoe<span class=\"deg\">, LLM, JD</span>", "HG", "Director", "Head of Legal, Noeon Research · Counsel, Kojima Law Offices",
     "AI Safety Tokyo’s governance and regulation lead. Harold bridges the technical and policy tracks and anchors the group’s hosting at Kojima Law Offices.",
     "https://www.linkedin.com/in/hgodsoe/"),
    ("Van Nguyen<span class=\"deg\">, PhD</span>", "VN", "Director", "Research Director, Z&amp;Alpha Initiative · Publisher, Oddly normal (podcast &amp; books)",
     "Educator, book publisher, and podcaster with over a decade of community building and science education. Van develops academic partnerships, publishes foundational AI texts, and connects AI Safety Tokyo with AI safety networks across Asia.",
     "https://www.linkedin.com/in/van-nguyen-14914a26/"),
    ("Blaine William Rogers", "BR", "Founder, Director", "Research Communications Officer, Noeon Research",
     "Blaine founded AI Safety Tokyo in January 2023. At Noeon Research he works as Research Communications Officer, and at AI Safety Tokyo he leads its annual conference, which brings Japan-based researchers together with leading AI safety groups from abroad.",
     None),
]
ADVISERS = [
    ("Colin Rowat<span class=\"deg\">, PhD</span>", "CR", "Special Adviser", "Senior Research Scientist, Rakuten Institute of Technology",
     "An interdisciplinary economic theorist based in Tokyo, Colin brings economics and finance insight to multidisciplinary teams. He was previously at the University of Birmingham, the Turing Institute, G-Research and the Economist Intelligence Unit."),
    ("Julian Schrittwieser", "JS", "Special Adviser", "AI researcher, Anthropic",
     "Julian joined Anthropic after a decade at Google DeepMind, where he was a core contributor to AlphaGo, AlphaZero and MuZero, and first author of the MuZero paper."),
]
MEMBERS = [
    ("Eliezer Yudkowsky", "Machine Intelligence Research Institute, Senior Research Fellow", None),
    ("André Röhm", "The University of Tokyo, Project Associate Professor", None),
    ("Kaitlan Melone", "Noeon Research, Operations and Talent Acquisition Liaison", "https://www.linkedin.com/in/kaitlan-melone-691704122/"),
    ("Shuto Araki", "Amazon Web Services, Solutions Architect II", "https://linkedin.com/in/shuto-araki/"),
    ("Domenic Denicola", "Google, Staff Software Engineer", "https://www.linkedin.com/in/domenicdenicola/"),
    ("Brandon Wilson", "Rainlab, Software Engineer", "https://rainlab.co.jp/"),
    ("Saurabh Kumar", "Adora, Co-Founder", "https://www.linkedin.com/in/saurabh-kumar-82417a137/"),
    ("Kenneth Ong", "ST Engineering, Senior Research Engineer", "https://www.linkedin.com/in/kenneth-ongjk/"),
    ("Shun Yoshizawa", "CIRL @ U Tokyo, PhD Student", "https://loop.frontiersin.org/people/2401403/bio"),
    ("Akaki Kuumeri", "Akaki Controllers, Founder", "https://www.linkedin.com/in/akaki-kuumeri/"),
    ("Alyssa Yap", "U Tokyo, Master’s Student", "https://www.linkedin.com/in/alyssa-castillo-yap/"),
    ("Luis Costigan", "Effective Altruism Japan, Founder", "https://eajapan.org/"),
    ("Masayuki “Moon” Nagai", "RIKEN, Research Assistant", "https://linkedin.com/in/masayuki-moon-nagai"),
    ("Rungsiman Naratwong", "National Institute of Informatics, Research Assistant", "https://www.linkedin.com/in/rungsiman/"),
    ("JT Booth", "Bodygram, Senior Software Engineer", "https://www.linkedin.com/in/jtbooth/"),
    ("Dr. Marcin Konowalczyk", "Blue Copal, Snake Wrangler", "https://www.linkedin.com/in/marcin-konowalczyk-838b3a80/"),
    ("Kaja Molińska", "Lex Dinamica, Data Privacy Consultant", "https://www.linkedin.com/in/kajamolinska/"),
    ("Andrei Krutikov", "Noeon Research, CEO", "https://www.linkedin.com/in/andrei-krutikov/"),
    ("Kenny Song", "Citadel AI, Co-Founder", "https://www.linkedin.com/in/kennysong/"),
    ("Marko Simic", "Ascent Robotics, CTO", "https://www.linkedin.com/in/simicvm/"),
    ("Ken Mogi", "CIRL @ U Tokyo, Project Professor", "https://en.wikipedia.org/wiki/Ken_Mogi"),
    ("Nicky Pochinkov", "Independent AI Safety Researcher", "https://www.linkedin.com/in/nicky-pochinkov/"),
    ("Stephen Fowler", "Independent AI Safety Researcher", "https://www.linkedin.com/in/stephen-fowler-1579a7233"),
    ("Alana X", "Independent AI Safety Researcher", None),
]
PHOTOS = {'AR':'andre-roehm','CR':'colin-rowat','JS':'julian-schrittwieser','BR':'blaine-william-rogers','KK':'kazuki-kimura','EK':'esa-koskinen','HG':'harold-godsoe','VN':'van-nguyen'}
TEAM_CSS = """
.board{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(18px,2.6vw,28px);margin-top:44px}
.board .person:last-child:nth-child(odd){grid-column:1/-1;justify-self:center;width:calc((100% - clamp(18px,2.6vw,28px))/2)}
@media (max-width:900px){.board{grid-template-columns:minmax(0,1fr)}.board .person:last-child:nth-child(odd){width:100%}}
.person{display:grid;grid-template-columns:92px minmax(0,1fr);gap:24px;padding:clamp(22px,3vw,34px);border:1px solid var(--line);border-radius:22px;background:var(--card)}
.av{width:92px;height:92px;border-radius:50%;object-fit:cover;display:grid;place-items:center;color:#fff;font-weight:500;font-size:28px;letter-spacing:.04em;background:linear-gradient(160deg,#8a8a8a,#3a3a3a)}
.person h3{font-size:24px;margin-bottom:4px}
.person .deg{font-size:18px;color:var(--mute);letter-spacing:0}
.person .role{color:var(--accent);font-size:15px;margin:0}
.person .aff{color:var(--mute);font-size:14px;margin:4px 0 14px}
.person p{font-size:16px}
.person .arrow{font-size:15px}
@media (max-width:520px){.person{grid-template-columns:minmax(0,1fr)}.av{width:72px;height:72px;font-size:22px}}
.members{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,270px),1fr));gap:0 34px;list-style:none;padding:0;margin:40px 0 0}
.members li{padding:15px 0;border-top:1px solid var(--line)}
.members b{display:block;font-weight:500}
.members span{color:var(--mute);font-size:14.5px;line-height:1.45;display:inline-block}
"""
def team(ph):
    cards = ""
    for name, ini, role, aff, bio, li in BOARD:
        link = ""
        av = f'<img class="av" src="assets/people/{PHOTOS[ini]}.jpg" alt="" width="92" height="92">' if ini in PHOTOS else f'<div class="av" aria-hidden="true">{ini}</div>'
        cards += f'''<article class="person">{av}<div>
<h3>{name}</h3><p class="role">{role}</p><p class="aff">{aff}</p><p>{bio}</p>{link}</div></article>
'''
    adv = ""
    for name, ini, role, aff, bio in ADVISERS:
        av = f'<img class="av" src="assets/people/{PHOTOS[ini]}.jpg" alt="" width="92" height="92">' if ini in PHOTOS else f'<div class="av" aria-hidden="true">{ini}</div>'
        adv += f'''<article class="person">{av}<div>
<h3>{name}</h3><p class="role">{role}</p><p class="aff">{aff}</p><p>{bio}</p></div></article>
'''
    mem = ""
    for name, aff, url in MEMBERS:
        mem += f"<li><b>{name}</b><span>{aff}</span></li>"
    return ph("Who we are", "", "", "The people building AI Safety Tokyo.",
              "AI Safety Tokyo is a general incorporated association (一般社団法人) based in Tokyo. Our executive board brings together expertise in technical research, engineering, governance, and community building.") + f'''<main>
<section class="sec"><div class="wrap">
<p class="eye">Executive board <span lang="ja">理事会</span></p>
<h2>Our directors</h2>
<div class="board">
{cards}</div>
</div></section>
<section class="sec alt adv"><div class="wrap">
<p class="eye">Advisory board <span lang="ja">顧問</span></p>
<h2>Special Advisers</h2>
<div class="board">
{adv}</div>
</div></section>
<section class="sec"><div class="wrap">
<p class="eye">Community <span lang="ja">仲間たち</span></p>
<h2>Members and honoured guests</h2>
<ul class="members">{mem}</ul>
</div></section>
''' + cta("Want to get involved?", "Whether you are a researcher, a professional considering a pivot, a domain expert, or a funder, there is a role for you in shaping how transformative AI develops — from Japan.") + "</main>\n"

# ---------------------------------------------------------------- FOUNDING STORY
STORY_CSS = """
.facts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;margin-top:48px;border-top:1px solid var(--line)}
.facts div{padding:26px 24px 8px 0}
.facts div+div{padding-left:24px;border-left:1px solid var(--line)}
.facts b{display:block;font-size:clamp(28px,3.2vw,42px);font-weight:500;line-height:1.1;color:var(--accent)}
.facts span{color:var(--mute);font-size:15px}
@media (max-width:700px){.facts{grid-template-columns:minmax(0,1fr)}.facts div+div{padding-left:0;border-left:0;border-top:1px solid var(--line)}}
.tl{list-style:none;margin:48px 0 0;padding:0;position:relative}
.tl::before{content:"";position:absolute;left:clamp(96px,12vw,140px);top:8px;bottom:8px;width:2px;background:linear-gradient(180deg,rgba(255,255,255,.3),var(--amber),var(--ember))}
.tl li{display:grid;grid-template-columns:clamp(96px,12vw,140px) minmax(0,1fr);gap:clamp(24px,4vw,48px);padding:0 0 38px;position:relative}
.tl li::after{content:"";position:absolute;left:calc(clamp(96px,12vw,140px) - 8px);top:10px;width:18px;height:18px;border-radius:50%;background:#f1ece4;border:4px solid var(--amber);box-sizing:border-box}
.tl b{font-size:clamp(26px,3vw,36px);font-weight:500;line-height:1;color:#fff}
.tl p{margin:2px 0 0;padding-left:8px;font-size:clamp(17px,1.6vw,19px)}
.tl small{display:block;color:var(--amber);font-size:14px;margin-bottom:4px}
.allies{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;margin-top:36px}
@media (max-width:700px){.allies{grid-template-columns:minmax(0,1fr)}}
.ally{display:block;padding:28px 30px;border-radius:20px;border:1px solid var(--line);background:var(--card);text-decoration:none;transition:border-color .2s,transform .2s}
.ally:hover{border-color:var(--accent);transform:translateY(-2px)}
.ally b{display:block;font-size:22px;font-weight:500;margin-bottom:4px}
.ally span{color:var(--mute);font-size:15px}
.ally span::after{content:" →";color:var(--accent)}
"""
def story(ph):
    return ph("Founding story", "", "", "We’re a thriving advocacy group for AI safety in Japan.",
              "AI Safety Tokyo was founded in January 2023 and is headquartered in Shibuya.") + '''<main>
<section class="sec"><div class="wrap">
<p class="eye">How it began</p>
<div class="two">
<h2>A monthly seminar that grew into a community.</h2>
<div>
<p class="big-lead">Our mission is to get academics, students and professionals in Japan thinking about and working in AI safety, whether through technical alignment research, developing good policies for AI governance, or otherwise.</p>
<p>Our central activity is a monthly seminar and reading group, keeping our attendees’ fingers on the pulse of the AI safety literature.</p>
</div>
</div>
<div class="facts">
<div><b>January 2023</b><span>Founded</span></div>
<div><b>Shibuya</b><span>Headquarters</span></div>
<div><b>Monthly seminar</b><span>Our core activity</span></div>
</div>
</div></section>

<section class="sec band"><div class="wrap">
<p class="eye">Milestones</p>
<h2>From a reading group to a national bridge.</h2>
<ol class="tl">
<li><b>2023</b><p><small>January</small>AI Safety Tokyo is founded in Shibuya and begins its monthly seminar series.</p></li>
<li><b>2024</b><p><small>Conference</small>Co-organizes TAIS 2024 with Noeon Research, connecting Japan-based researchers with leading groups abroad.</p></li>
<li><b>2025</b><p><small>Conference</small>Co-organizes TAIS 2025 with Noeon Research.</p></li>
<li><b>2026</b><p><small>Diplomacy</small>Co-organizes the International AI Safety Report Briefing and Panel Discussion with British Embassy Tokyo and the UK AI Security Institute.</p></li>
</ol>
</div></section>

<section class="sec"><div class="wrap">
<p class="eye">Who we work with</p>
<h2>Building the field together.</h2>
<p class="big-lead">AI Safety Tokyo works alongside other groups like AI Alignment Network and Effective Altruism Japan to create a world where AI is safe, robust, and aligned by default.</p>
<div class="allies">
<a class="ally" href="https://aialign.net/"><b>AI Alignment Network</b><span>aialign.net</span></a>
<a class="ally" href="https://eajapan.org/"><b>Effective Altruism Japan</b><span>eajapan.org</span></a>
</div>
</div></section>
''' + cta("Explore our mission, programs, and plans", "See what we do, why it matters for Japan, and where we’re going next.", btn="Our mission", href="mission.html", show_mail=False) + "</main>\n"

# ---------------------------------------------------------------- COMING SOON
SOON_CSS = """.ph{min-height:min(70vh,560px)}
.soon-links{display:flex;flex-wrap:wrap;gap:14px;margin-top:30px}
.soon-links .btn.ghost{background:transparent;color:#fff;box-shadow:inset 0 0 0 1px rgba(255,255,255,.5)}"""
def soon(ph):
    return ph("Coming soon", "準備中", "準備中", '<span id="soon-title">This page</span>',
              "This part of the new site is being built. In the meantime, start with our mission or say hello.",
              '<div class="soon-links"><a class="btn" href="mission.html">Our mission</a><a class="btn ghost" href="mailto:' + EMAIL + '">' + EMAIL + '</a></div>') + "<main></main>\n"

def conference_2027(ph):
    return ph("Coming soon", "準備中", "準備中", "2027 Tokyo Conference",
              "Details will be announced soon. In the meantime, start with our mission or see our past conferences.",
              '<div class="soon-links"><a class="btn" href="mission.html">Our mission</a><a class="btn ghost" href="past-conferences.html">Past conferences</a></div>') + "<main></main>\n"

PAGES = {
    "index.html": ("AI Safety Tokyo", "Homepage of AI Safety Tokyo, a community in Japan for AI safety learning and connection. A full-screen photo of Mount Fuji and the Tokyo skyline at dusk with a Japanese welcome and a Learn More button.", HOME_CSS, "home", None, home),
    "mission.html": ("Our mission · AI Safety Tokyo", "AI Safety Tokyo's mission page: context, the talent gap, theory of change, two pillars of work and a roadmap. Dusk-toned bands, a Fuji skyline header and a station-style roadmap.", MISSION_CSS, "mission", "about", mission),
    "team.html": ("Who we are · AI Safety Tokyo", "AI Safety Tokyo's team page with the executive board and a directory of members and honoured guests, in a dusk palette with sunset-gradient avatars.", TEAM_CSS, "team", "about", team),
    "story.html": ("Founding story · AI Safety Tokyo", "AI Safety Tokyo's founding story: founded in Shibuya in 2023 around a monthly seminar, with a milestone timeline and partner organizations.", STORY_CSS, "story", "about", story),
    "conference-2027.html": ("2027 Tokyo Conference · AI Safety Tokyo", "Placeholder page for AI Safety Tokyo's 2027 Tokyo Conference: details to be announced, with links to the mission page and past conferences.", SOON_CSS, "conference", "conference-2027", conference_2027),
    "soon.html": ("Coming soon · AI Safety Tokyo", "Placeholder page for sections of the AI Safety Tokyo site still being built, with links back to the mission page.", SOON_CSS, "soon", None, soon),
}


def home_page(fonts, search, hdr):
    """The original homepage, cloned. Only the tabs changed, and Learn More now opens Our mission."""
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>AI Safety Tokyo</title>
<meta name="claude:search" content="{search}">
{fonts}
<link rel="stylesheet" href="assets/home.css"><link rel="stylesheet" href="assets/header.css"></head>
<body class="home"><a class="skip" href="#page">Skip to Content</a>{hdr}<main id="page"><section class="home-hero"><img class="hero-image" src="assets/hero.jpg" alt="Mount Fuji and Tokyo at sunset" fetchpriority="high"><div class="hero-shade"></div><canvas class="hero-grain" aria-hidden="true"></canvas><div class="home-content"><h1 lang="ja">ようこそ</h1><div class="home-description"><p>Artificial intelligence is here, and it’s changing our world. Let’s make sure we get it right.</p></div><a class="pill" href="mission.html">Learn More</a></div></section></main><footer><h2>AI Safety Tokyo</h2><p>email: <a href="mailto:{EMAIL}">{EMAIL}</a></p><p class="legal">© 2026 一般社団法人AI Safety Tokyo (AI Safety Tokyo General Incorporated Association) · Corporate Number 2011005010403</p></footer>
<script src="assets/site.js"></script><script src="assets/grain.js"></script></body></html>
'''


# ---------------------------------------------------------------- EVENTS (Benkyokai, AI Safety Meetups)
import json as _json, html as _html, re as _re, datetime as _dt, urllib.parse as _up
_EV = _json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'data', 'events.json'), encoding='utf-8'))
_MON = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']

def _parse(e):
    d = _dt.datetime.strptime(' '.join(e['d'].split()[1:]), '%d %B %Y').date()
    m = _re.match(r'(\d+):(\d+)\s*–\s*(\d+):(\d+)', e['tm'] or '')
    return d, m

def _gcal(e, d, m):
    if not m: return ''
    jst = _dt.timezone(_dt.timedelta(hours=9))
    s = _dt.datetime(d.year, d.month, d.day, int(m[1]), int(m[2]), tzinfo=jst).astimezone(_dt.timezone.utc)
    t = _dt.datetime(d.year, d.month, d.day, int(m[3]), int(m[4]), tzinfo=jst).astimezone(_dt.timezone.utc)
    q = {'action': 'TEMPLATE', 'text': _html.unescape(e['t']), 'dates': s.strftime('%Y%m%dT%H%M%SZ') + '/' + t.strftime('%Y%m%dT%H%M%SZ'), 'location': e['loc']}
    return 'https://www.google.com/calendar/render?' + _up.urlencode(q)

EVENTS_CSS = """
.ev-intro{position:relative;overflow:hidden;isolation:isolate;color:#f1ece4;background:linear-gradient(180deg,rgba(36,34,30,.62) 0%,rgba(36,34,30,.38) 45%,rgba(36,34,30,.12) 75%,rgba(24,22,19,.45) 100%),url(assets/hero.jpg) center bottom/cover no-repeat #3b3935;--pt:clamp(120px,25svh,230px);padding:var(--pt) 0 clamp(150px,13vw,200px)}
.ev-intro>.wrap{max-width:1380px;padding:0 clamp(24px,4vw,64px)}
.ev-intro::after{content:"";position:absolute;left:0;right:0;bottom:0;height:3px;background:linear-gradient(90deg,transparent,var(--amber) 30%,var(--ember) 70%,transparent)}
.lights{position:absolute;inset:-40px;pointer-events:none;z-index:-1}
.lights i{position:absolute;border-radius:50%;background:#ffcf8f;filter:blur(1px);opacity:.12;animation:drift 18s ease-in-out infinite alternate}
.lights i:nth-child(3n){background:#fff}
.lights.paused i{animation-play-state:paused}
@keyframes drift{to{transform:translate(20px,-80px);opacity:.3}}
.ev-grid{display:grid;grid-template-columns:minmax(0,37%) minmax(0,1fr);gap:5.5%;align-items:start}
@media (max-width:860px){.ev-grid{grid-template-columns:minmax(0,1fr);gap:40px}.ev-copy{order:-1}.ev-intro{padding-top:124px}.cal{margin:0 auto;width:100%}}
.cal{background:rgba(28,27,24,.38);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);border:1px solid rgba(236,160,91,.25);border-radius:20px;padding:clamp(14px,2.6svh,26px) 28px clamp(12px,2svh,20px)}
.cal-head{display:flex;justify-content:space-between;align-items:center;margin-bottom:18px}
.cal-head h2{font-size:19px;margin:0;letter-spacing:0}
.cal-head button{width:44px;height:44px;border:0;border-radius:50%;background:none;color:inherit;font-size:24px;cursor:pointer}
.cal-head button:hover{background:rgba(255,255,255,.1)}
.cal table{table-layout:fixed;width:100%;border-collapse:collapse;text-align:center;font-size:14px}
.cal th{font-size:11.5px;font-weight:400;opacity:.6;height:clamp(28px,4.4svh,40px)}
.cal td{height:clamp(38px,6.1svh,54px)}
.cal td a,.cal td span{display:inline-flex;align-items:center;justify-content:center;width:38px;height:38px;border-radius:50%;text-decoration:none}
.cal td a{border:1px solid var(--amber);color:#fff;box-shadow:0 0 14px rgba(236,160,91,.45)}
.cal td a:hover{background:var(--amber);color:#24221e}
.cal td .today{background:rgba(255,255,255,.16)}
.cal-note{font-size:13px;min-height:20px;text-align:center;margin:8px 0 0;color:rgba(241,236,228,.7);max-width:none}
.ev-copy h1{font:400 clamp(34px,4vw,52px)/1.15 "DotGothic16",monospace;letter-spacing:.06em;margin-bottom:.7em;color:#ffb35c;text-shadow:0 0 6px rgba(255,160,70,.9),0 0 18px rgba(236,120,40,.6);-webkit-mask:radial-gradient(circle,#000 1.25px,rgba(0,0,0,.18) 1.7px) 0 0/4px 4px;mask:radial-gradient(circle,#000 1.25px,rgba(0,0,0,.18) 1.7px) 0 0/4px 4px}
.ev-copy p{color:rgba(241,236,228,.88);font-size:clamp(14.5px,1.1vw,16px);line-height:1.45;letter-spacing:.01em}
.ev-copy p+p{margin-top:.9em}
.ev-copy a{color:#ffb35c}
.ev-more{text-align:center;margin:0 auto;max-width:980px}
.ev-top{display:flex;flex-direction:column;min-height:calc(100svh - var(--pt) - 16px)}
.ev-top .ev-more{margin-top:auto;padding-top:clamp(34px,5svh,80px)}
.ev-join .ev-more{margin-top:clamp(80px,11svh,130px)}
.ev-more h2{font-size:clamp(21px,2.25vw,33px);font-weight:300;line-height:1.25;color:rgba(245,242,236,.94);margin:0;letter-spacing:-.015em;text-wrap:balance}
.ev-more a{color:#eaa877}
.ev-intro a{text-decoration:none}
.ev-intro a:hover,.ev-intro a:focus-visible{text-decoration:underline;text-underline-offset:3px}
.pause{position:absolute;bottom:18px;right:22px;width:44px;height:44px;border:1px solid rgba(255,255,255,.3);border-radius:50%;background:transparent;color:#fff;cursor:pointer;font-size:13px}
.event-list{padding:clamp(70px,9vw,134px) 0 70px}
.year-filter{display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:4px clamp(14px,2.4vw,28px);margin:0 0 64px}
.year-filter button{min-height:44px;padding:0 4px;border:0;background:none;color:var(--ink);font:inherit;font-size:clamp(18px,1.8vw,22px);cursor:pointer;text-underline-offset:8px;text-decoration-thickness:1px}
.year-filter button:hover{color:var(--accent)}
.year-filter button[aria-pressed=true]{color:var(--accent);text-decoration:underline}
.year-filter .sep{color:#a9a193;font-size:20px}
.event-card[hidden]{display:none}
.no-events{text-align:center;color:var(--mute);margin:0 auto 64px;max-width:52ch}
.no-events[hidden]{display:none}
.no-events a{color:var(--accent)}
.event-card{display:grid;grid-template-columns:min(calc(min(96vw,1342px) * .35),45%) minmax(0,1fr);column-gap:40px;margin-bottom:68px;scroll-margin-top:24px}
@media (max-width:767px){.event-card{grid-template-columns:minmax(0,1fr);row-gap:25px;margin-bottom:90px}}
.event-image{position:relative;display:block;align-self:start;aspect-ratio:1.5;background:#e4ded3}
.event-image img{width:100%;height:100%;object-fit:cover}
.event-image.none{background:linear-gradient(180deg,#8a8781,#3b3935)}
.date-badge{position:absolute;top:10px;left:10px;background:#f5f5f5;color:#121212;width:64px;min-height:75px;text-align:center;padding:6px}
.date-badge span{display:block;font-size:15px}
.date-badge strong{display:block;font-size:30px;font-weight:400;line-height:1.3}
.event-info{display:flex;flex-direction:column;align-items:flex-start}
.event-info .event-link{margin-top:auto;padding-top:10px}
.event-info h2{font-size:clamp(20px,1.9vw,26px);line-height:1.2;margin-bottom:10px;letter-spacing:-.01em}
.event-meta{font-size:13.5px;line-height:1.5;color:var(--mute)}
.event-meta div{margin:0}
.event-location{margin-top:4px}
.calendar-links{margin-top:4px}
.event-meta a{color:inherit;text-decoration:none}
.event-meta a:hover{color:var(--accent)}
.event-link{display:inline-block;margin-top:10px;font-size:15px;color:var(--accent);text-decoration:none}
.event-link:hover{text-decoration:underline}
.excerpt{margin-top:12px;font-size:15px;line-height:1.5;display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:4;line-clamp:4;overflow:hidden}
.excerpt p{margin:0 0 .6em;max-width:none}
@media (max-width:1000px){.excerpt{-webkit-line-clamp:3;line-clamp:3}}
@media (max-width:767px){.excerpt{-webkit-line-clamp:5;line-clamp:5}}
.excerpt a{color:var(--accent)}
"""

def _intro(title_html, paras_html, note_html, cal_data):
    return f'''<main>
<section class="ev-intro">
<div class="wrap ev-top">
<div class="ev-grid">
<div class="cal" aria-label="Event calendar" role="region">
<div class="cal-head"><button type="button" data-m="-1" aria-label="Previous month">‹</button><h2 id="cal-month"></h2><button type="button" data-m="1" aria-label="Next month">›</button></div>
<table><thead><tr><th>Su</th><th>Mo</th><th>Tu</th><th>We</th><th>Th</th><th>Fr</th><th>Sa</th></tr></thead><tbody id="cal-days"></tbody></table>
<p class="cal-note" id="cal-note"></p>
</div>
<div class="ev-copy">{title_html}{paras_html}</div>
</div>
<div class="ev-more">{note_html.split("</h2>",1)[0]}</h2></div>
</div>
<div class="wrap ev-join"><div class="ev-more">{note_html.split("</h2>",1)[1]}</div></div>
</section>
<script type="application/json" id="cal-data">{_json.dumps(cal_data, ensure_ascii=False)}</script>
'''

def benkyokai(ph):
    cal = []
    out = ""
    for i, e in enumerate(_EV):
        d, m = _parse(e)
        cal.append({'date': d.isoformat(), 'title': _html.unescape(e['t']), 'id': e['slug']})
        img = f'<img src="assets/events/{e["pic"]}" alt="" loading="lazy" width="672" height="448">' if e['pic'] else ''
        loc = (f'<div class="event-location">{e["loc"]} <a href="{e.get("map") or "https://maps.google.com/?q=" + _up.quote(e["loc"])}">(map)</a></div>' if e['loc'] else '') + (f'<div>Online: <a href="{e["online"]}">Google Meet</a></div>' if e.get('online') else '') + (f'<div><a href="{e["register"]}">Register on Luma</a></div>' if e.get('register') else '')
        ex = ''.join('<p>' + x.replace('href="/benkyoukai/', 'href="#') + '</p>' for x in e['x'])
        g = _gcal(e, d, m)
        gl = f'<div class="calendar-links"><a href="{g}">Google Calendar</a></div>' if g else ''
        out += f'''<article class="event-card" id="{e['slug']}" data-year="{d.year}"><div class="event-image{'' if e['pic'] else ' none'}">{img}</div>
<div class="event-info"><h2>{e['t']}</h2><div class="event-meta"><div>{e['d']}</div><div>{e['tm']}</div>{loc}{gl}</div><div class="excerpt">{ex}</div><a class="event-link" href="session.html#{e['slug']}">View Event →</a></div></article>
'''
    title = '<h1 lang="ja">勉強会しませんか</h1>'
    paras = ('<p>We meet once a month to discuss a safety-related topic; a paper hot off the presses or a recent advance in policy. Our discussions are pitched at an interested technical layperson. We don’t assume any domain knowledge—our members have diverse academic backgrounds that span computer science, mathematics, physics, law, and philosophy. Our meetings feel like university seminars for the intro-to-safety course that your university doesn’t offer yet.</p>'
             f'<p>If you’re interested in joining the monthly seminar, please email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>'
             '<p>See upcoming sessions and <a href="https://luma.com/aisafety.tokyo">subscribe on Luma</a>.</p>')
    note = f'<h2>Scroll down to see a list of topics we have covered recently.</h2><h2>If you’re interested in joining the monthly seminar, please email <a href="mailto:{EMAIL}">{EMAIL}</a></h2>'
    yrs = {}
    for e in _EV:
        y = _parse(e)[0].year
        yrs[y] = yrs.get(y, 0) + 1
    ybtn = '<span class="sep" aria-hidden="true">|</span>'.join(f'<button type="button" data-year="{y}" aria-pressed="false">{y}</button>' for y, n in sorted(yrs.items(), reverse=True))
    return _intro(title, paras, note, cal) + f'''<section class="event-list" aria-label="Seminar events"><div class="wrap">
<div class="year-filter" role="group" aria-label="Show sessions by year">{ybtn}</div>
{out}</div></section>
''' + cta("Join the next monthly seminar", "Sessions are in English and open to anyone curious about AI safety — no background required.") + "</main>\n"

def _cards(evs, page):
    out = ""
    for e in evs:
        d, m = _parse(e)
        img = f'<img src="assets/events/{e["pic"]}" alt="" loading="lazy" width="672" height="448">' if e.get('pic') else ''
        loc = (f'<div class="event-location">{e["loc"]} <a href="{e.get("map") or "https://maps.google.com/?q=" + _up.quote(e["loc"])}">(map)</a></div>' if e['loc'] else '') + (f'<div><a href="{e["register"]}">Register on Luma</a></div>' if e.get('register') else '')
        ex = ''.join('<p>' + x + '</p>' for x in e['x'])
        g = _gcal(e, d, m)
        gl = f'<div class="calendar-links"><a href="{g}">Google Calendar</a></div>' if g else ''
        out += f'''<article class="event-card" id="{e['slug']}" data-year="{d.year}"><div class="event-image{'' if e.get('pic') else ' none'}">{img}</div>
<div class="event-info"><h2>{e['t']}</h2><div class="event-meta"><div>{e['d']}</div><div>{e['tm']}</div>{loc}{gl}</div><div class="excerpt">{ex}</div><a class="event-link" href="{page}#{e['slug']}">View Event →</a></div></article>
'''
    return out

def pizza(ph):
    cal = [{'date': _parse(e)[0].isoformat(), 'title': _html.unescape(e['t']), 'id': e['slug']} for e in _PZ]
    title = '<h1>AI Safety Meetups</h1>'
    paras = ('<p>Evening meetups for anyone curious about AI safety — short talks, food and drinks, and time to meet people.</p>'
             '<p>Come to meet researchers, engineers, policymakers and students working on AI safety in Tokyo. No background required.</p>'
             f'<p>To hear about the next meetup, please email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>')
    note = f'<h2>Scroll down to see our meetups.</h2><h2>If you’re interested in joining, please email <a href="mailto:{EMAIL}">{EMAIL}</a></h2>'
    years = sorted({2027} | {_parse(e)[0].year for e in _PZ}, reverse=True)
    ybtn = '<span class="sep" aria-hidden="true">|</span>'.join(f'<button type="button" data-year="{y}" aria-pressed="false">{y}</button>' for y in years)
    return _intro(title, paras, note, cal) + f'''<section class="event-list" aria-label="AI Safety Meetups events"><div class="wrap">
<div class="year-filter" role="group" aria-label="Show meetups by year">{ybtn}</div>
<p class="no-events" hidden>No meetups scheduled for this year yet — check back soon, or email <a href="mailto:{EMAIL}">{EMAIL}</a> to hear about the next one.</p>
{_cards(_PZ, "meetup.html")}</div></section>
''' + cta("Want to host or speak at a meetup?", "We’re always looking for speakers and venues in Tokyo. Get in touch and tell us what you’d like to share.") + "</main>\n"

PAGES["benkyokai.html"] = ("Monthly seminar · AI Safety Tokyo", "AI Safety Tokyo's monthly seminar page: an event calendar over a dusk background, and an archive of past seminar topics with images and dates.", EVENTS_CSS, "benkyokai", "events", benkyokai)
PAGES["pizza.html"] = ("AI Safety Meetups · AI Safety Tokyo", "AI Safety Tokyo's evening meetup page with an event calendar over a dusk background.", EVENTS_CSS, "pizza", "events", pizza)


# ---------------------------------------------------------------- AI SAFETY PIZZA events (newest first)
_PZ = [{
    'slug': 'ai-security-governance-roundtable',
    't': 'AI Security &amp; Governance Roundtable: Perspectives from Singapore and Tokyo',
    'd': 'Thursday 17 December 2026', 'tm': '18:30 – 21:00',
    'loc': 'Impact HUB Tokyo', 'map': 'https://www.google.com/maps/search/?api=1&amp;query=35.6339253%2C139.70813429999998&amp;query_place_id=ChIJN8ZpFiOLGGARl5gv5fDdSjo',
    'register': 'https://luma.com/d71y0qi0', 'pic': 'pizza-2026-12.jpg',
    'x': ['Join AI Safety Tokyo for an informal evening roundtable on AI security, AI governance and cybersecurity, bringing together practitioners from Japan and Southeast Asia.'],
    'body': ('<p>Join AI Safety Tokyo for an informal evening roundtable on AI security, AI governance and cybersecurity, bringing together practitioners from Japan and Southeast Asia.</p>'
             '<p>Wei Loong Siow, Senior Lead Privacy Counsel at CrowdStrike, will open with a short sharing on:</p>'
             '<ul><li>How AI safety and cybersecurity policies are playing out in practice in Singapore</li>'
             '<li>What we’re seeing from the front lines: how AI is changing attacks, and what recent incidents teach us</li>'
             '<li>AI governance in practice: lessons from regulated environments</li></ul>'
             '<p>Then we’ll open it up. What are you and your organization most worried about right now? What challenges are you facing with AI governance, AI security or cybersecurity? Bring your questions, problems and insights. Harold Godsoe, a lawyer and director of AI Safety Tokyo, will moderate the discussion.</p>'
             '<p><strong>Schedule</strong></p>'
             '<ul><li>18:30 Doors open, welcome</li><li>18:45 Opening remarks from Wei Loong</li><li>19:00 Roundtable discussion, moderated by Harold</li><li>20:00 Networking over pizza and drinks</li><li>21:00 Close</li></ul>'
             '<p><strong>Who should come:</strong> AI safety researchers, cybersecurity practitioners, governance and policy professionals from industry and government, and students interested in these topics.</p>'
             '<p>Food and drinks are kindly sponsored by CrowdStrike.</p>'
             '<p>Space is limited, and registrations require approval. <a href="https://luma.com/d71y0qi0">Request to join on Luma</a>.</p>'
             '<p>Impact HUB Tokyo, 〒153-0063 Tokyo, Meguro City, Meguro 2-11-3, 印刷工場 1F</p>'),
}]

# ---------------------------------------------------------------- SESSION PAGES (one page, one article per session, shown by #slug)
SESSION_CSS = """
.sess-top{position:relative;color:#fff;background:linear-gradient(180deg,rgba(36,34,30,.55),rgba(36,34,30,.15) 70%,rgba(24,22,19,.35)),url(assets/hero.jpg) center 85%/cover no-repeat #3b3935;padding:130px 0 64px}
.sess-top a{color:#fff;text-decoration:none;font-size:16px}
.sess-top a:hover{text-decoration:underline}
.sess-top p{margin:10px 0 0;color:rgba(255,255,255,.8);font-size:15px}
.event-detail{padding:clamp(56px,7vw,90px) 0 80px}
.event-detail-grid{display:grid;grid-template-columns:29% minmax(0,1fr);gap:3.7%}
@media (max-width:767px){.event-detail-grid{grid-template-columns:minmax(0,1fr);gap:40px}}
.event-detail h1{font-size:clamp(26px,2.4vw,32px);line-height:1.2;margin-bottom:28px;letter-spacing:-.01em}
.event-meta{font-size:15px;line-height:1.65}
.event-location{margin-top:20px}
.calendar-links{margin-top:20px}
.event-meta a{color:var(--accent);text-decoration:none}
.event-meta a:hover{text-decoration:underline}
.event-body{font-size:17px;line-height:1.6}
.event-body p{margin:0 0 1.1em;max-width:none}
.event-body a{color:var(--accent)}
.event-body blockquote{margin:1.2em 0;padding:4px 0 4px 24px;border-left:2px solid var(--amber);color:var(--mute)}
.event-body ul,.event-body ol{padding-left:1.4em;margin:0 0 1.1em}
.event-neighbors{display:grid;grid-template-columns:1fr 1fr;gap:50px;margin-top:90px;padding-top:28px;border-top:1px solid var(--line)}
.event-neighbors a{text-decoration:none;color:inherit}
.event-neighbors a:hover h2{color:var(--accent)}
.event-neighbors .next{text-align:right}
.event-neighbors span,.event-neighbors small{display:block;margin-bottom:6px;color:var(--mute);font-size:14px}
.event-neighbors h2{font-size:clamp(20px,2vw,26px);line-height:1.25;margin:0;transition:color .2s}
@media (max-width:767px){.event-neighbors{gap:24px}}
.event-detail[hidden]{display:none}
"""

def _fix_links(h):
    h = h.replace('href="/benkyoukai/', 'href="session.html#')
    h = _re.sub(r'href="/about#[^"]*"', 'href="team.html"', h)
    h = h.replace('href="/s/', 'href="https://aisafety-tokyo-demo.vercel.app/s/')
    return h

def _detail(evs, page, back_href, label):
    arts = ""
    n = len(evs)
    for i, e in enumerate(evs):
        d, m = _parse(e)
        loc = (f'<div class="event-location">{e["loc"]} <a href="{e.get("map") or "https://maps.google.com/?q=" + _up.quote(e["loc"])}">(map)</a></div>' if e['loc'] else '') + (f'<div>Online: <a href="{e["online"]}">Google Meet</a></div>' if e.get('online') else '') + (f'<div><a href="{e["register"]}">Register on Luma</a></div>' if e.get('register') else '')
        g = _gcal(e, d, m)
        gl = f'<div class="calendar-links"><a href="{g}">Google Calendar</a></div>' if g else ''
        # list is newest first: "previous" = older (i+1), "next" = newer (i-1)
        prev = ''
        if i + 1 < n:
            p, pd = evs[i + 1], _parse(evs[i + 1])[0]
            prev = f'<a href="{page}#{p["slug"]}"><span>← Previous</span><small>{pd.day} {pd.strftime("%B %Y")}</small><h2>{p["t"]}</h2></a>'
        nxt = '<span></span>'
        if i > 0:
            q, qd = evs[i - 1], _parse(evs[i - 1])[0]
            nxt = f'<a class="next" href="{page}#{q["slug"]}"><span>Next →</span><small>{qd.day} {qd.strftime("%B %Y")}</small><h2>{q["t"]}</h2></a>'
        arts += f'''<article class="event-detail" id="{e['slug']}" data-title="{_html.escape(_html.unescape(e['t']))}" hidden><div class="wrap">
<div class="event-detail-grid"><aside><h1>{e['t']}</h1><div class="event-meta"><div>{e['d']}</div><div>{e['tm']}</div>{loc}{gl}</div></aside>
<div class="event-body">{_fix_links(e['body'])}</div></div>
<nav class="event-neighbors" aria-label="Adjacent events">{prev or '<span></span>'}{nxt}</nav>
</div></article>
'''
    return f'''<main>
<section class="sess-top"><div class="wrap"><a href="{back_href}">← Back to All Events</a><p>{label}</p></div></section>
{arts}</main>
<script>{{
  const show = () => {{
    const id = decodeURIComponent(location.hash.slice(1));
    const all = document.querySelectorAll('.event-detail');
    let hit = null;
    all.forEach(a => {{ const on = a.id === id; a.hidden = !on; if (on) hit = a; }});
    if (!hit) {{ location.replace('{back_href}'); return; }}
    document.title = hit.dataset.title + ' · AI Safety Tokyo';
    window.scrollTo(0, 0);
  }};
  addEventListener('hashchange', show);
  show();
}}</script>
'''

def session(ph):
    return _detail(_EV, "session.html", "benkyokai.html", "Monthly seminar")

def meetup(ph):
    return _detail(_PZ, "meetup.html", "pizza.html", "AI Safety Meetups")

PAGES["meetup.html"] = ("AI Safety Meetups event · AI Safety Tokyo", "A single AI Safety Tokyo evening meetup: title, date, time and place beside the full description, with links to other meetups, under a dusk photo of Mount Fuji.", SESSION_CSS, "pizza", "events", meetup)
PAGES["session.html"] = ("Monthly seminar session · AI Safety Tokyo", "A single AI Safety Tokyo seminar session: title, date, time and place beside the full write-up, with links to the previous and next sessions, under a dusk photo of Mount Fuji.", SESSION_CSS, "benkyokai", "events", session)

# ---------------------------------------------------------------- TRAINING: Technical AI safety
INCUBATOR_FORM = ""  # Google Form link goes here
TRAIN_CSS = """
.strips{display:block}
.strip{display:grid;grid-template-columns:min(calc(min(96vw,1342px) * .35),45%) minmax(0,1fr);column-gap:40px;margin-bottom:clamp(90px,9vw,120px);scroll-margin-top:110px}
.strip:last-child{margin-bottom:0}
.strip-img{position:relative;align-self:start;aspect-ratio:1.5;background:#3b3935;overflow:hidden}
.strip-img img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}
.strip-body{display:flex;flex-direction:column;align-items:flex-start}
.strip-body .eye{font-size:13.5px;margin:0 0 6px}
.strip-body h2{font-size:clamp(20px,1.9vw,26px);line-height:1.2;margin:0 0 10px;letter-spacing:-.01em}
.strip-body p{margin:0 0 .6em;font-size:15px;line-height:1.5;color:var(--mute);max-width:none}
.strip-body p.lede{color:var(--ink)}
.tags{display:flex;flex-wrap:wrap;gap:6px;margin:0;padding:0;list-style:none}
.tags li{font-size:12.5px;padding:4px 11px;border:1px solid var(--line);border-radius:999px;color:var(--ink)}
.strip-foot{margin-top:auto;width:100%;display:flex;align-items:flex-end;justify-content:space-between;gap:16px;padding-top:8px}.strip-foot .tags{margin:0}.strip-body .btn{flex:none;min-height:42px;padding:0 22px;font-size:15px;color:#24221e}
@media (max-width:560px){.strip-foot{flex-direction:column;align-items:flex-start}}@media (max-width:860px){.strip{grid-template-columns:minmax(0,1fr);row-gap:25px;margin-bottom:90px}}
.dirs-head{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);column-gap:40px;align-items:start;margin-bottom:34px}
.dirs-head h2{font-size:clamp(26px,2.6vw,36px);line-height:1.15;margin:0;letter-spacing:-.01em}
.dirs-head p{margin:0 0 .7em;font-size:16px;line-height:1.6;color:var(--mute)}
.dirs-head p:first-child{color:var(--ink)}
.dirs{list-style:none;margin:0 0 clamp(70px,8vw,110px);padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;counter-reset:d}
.dirs li{counter-increment:d;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:22px 22px 20px;position:relative}
.dirs li::before{content:counter(d,decimal-leading-zero);display:block;font:400 13px/1 "DotGothic16",monospace;color:var(--accent);letter-spacing:.08em;margin-bottom:12px}
.dirs h3{font-size:18px;line-height:1.3;margin:0 0 8px}
.dirs p{margin:0;font-size:14.5px;line-height:1.55;color:var(--mute)}
.dirs-note{margin:-80px 0 clamp(70px,8vw,110px);font-size:15px;color:var(--mute)}
@media (max-width:980px){.dirs{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:860px){.dirs-head{grid-template-columns:1fr;row-gap:16px}}
@media (max-width:560px){.dirs{grid-template-columns:1fr}}

"""

def technical(ph):
    ext = 'target="_blank" rel="noopener"'
    return ph("Technical AI safety", "", "", "Build the skills to make AI safe.",
              "AI Safety Tokyo organizes and hosts multiple technical AI Safety programs all year round to help researchers, engineers, and policy professionals build the skills to contribute to AI safety — from foundational courses to hands-on training and mentored projects.") + f'''<main>
<section class="sec"><div class="wrap">
<div class="strips">

<article class="strip" id="tara">
<div class="strip-img"><img src="assets/training/tara.svg" alt="" width="800" height="600"></div>
<div class="strip-body">
<p class="eye">Foundational course</p>
<h2>TARA Tokyo</h2>
<p class="lede">TARA, the Technical Alignment Research Accelerator, is a 14-week part-time course that teaches the technical foundations of AI safety, based on the ARENA curriculum.</p>
<p>The Tokyo cohort meets in person for full-day Saturday sessions, working through neural networks, transformers, mechanistic interpretability, reinforcement learning, model evaluations and alignment science, and ends with a three-week research project. It is built for software engineers, ML practitioners and students who can’t commit to a full-time program.</p>
<div class="strip-foot"><ul class="tags"><li>14 weeks, part-time</li><li>Saturdays, in person</li><li>Free (refundable bond)</li></ul><a class="btn amber" href="https://www.taraprogram.org/" {ext}>Learn more ↗</a></div>
</div>
</article>

<article class="strip" id="fast">
<div class="strip-img"><img src="assets/training/fast.svg" alt="" width="800" height="600"></div>
<div class="strip-body">
<p class="eye">Hands-on training</p>
<h2>FAST Tokyo</h2>
<p class="lede">FAST, the Frontier AI Security Training, is an intensive in-person program on securing advanced AI systems, developed by the Singapore AI Safety Hub (SASH).</p>
<p>Its five-day technical track is for security engineers and ML practitioners, who work alongside peers from around the world in guided technical exercises on frontier models, AI agents and the systems around them.</p>
<div class="strip-foot"><ul class="tags"><li>5 days</li><li>In person</li><li>Fully funded</li></ul><a class="btn amber" href="https://www.fast-training.ai/?track=technical&amp;location=japan" {ext}>Learn more ↗</a></div>
</div>
</article>


</div>
</div></section>
</main>'''

PAGES["technical.html"] = ("Technical AI safety · AI Safety Tokyo", "AI Safety Tokyo's technical training page: TARA Tokyo, FAST Tokyo and the Incubator Program, each shown as a strip with a dusk-themed illustration, a description and a link.", TRAIN_CSS, "technical", "capacity", technical)

# ---------------------------------------------------------------- TRAINING: AI governance
def governance(ph):
    mail = f"mailto:{EMAIL}?subject=" + _up.quote("AI governance programs")
    return ph("AI governance", "", "", "Shape how AI is governed.",
              "AI Safety Tokyo organizes and hosts AI governance programs to help policymakers, researchers, lawyers, and industry professionals build the knowledge to contribute to AI governance — from foundational courses to policy workshops and briefings.") + f'''<main>
<section class="sec"><div class="wrap">
<div class="strips">

<article class="strip" id="coming-soon">
<div class="strip-img"><img src="assets/training/governance.svg" alt="" width="800" height="600"></div>
<div class="strip-body">
<p class="eye">Coming soon</p>
<h2>New programs in development</h2>
<p class="lede">We’re preparing AI governance programs for Japan’s policy, legal and industry communities.</p>
<p>Details will be announced here. To hear when they launch, or to explore partnering with us, get in touch.</p>
<div class="strip-foot"><a class="btn amber" style="margin-left:auto" href="{mail}">Get in touch →</a></div>
</div>
</article>

</div>
</div></section>
</main>'''

PAGES["governance.html"] = ("AI governance · AI Safety Tokyo", "AI Safety Tokyo's AI governance training page: a dusk header with the programme description and a single coming-soon strip with a balance-scale illustration and a contact button.", TRAIN_CSS, "governance", "capacity", governance)


# ---------------------------------------------------------------- TRAINING: Incubator program
def incubator(ph):
    form = INCUBATOR_FORM or (f"mailto:{EMAIL}?subject=" + _up.quote("Incubator program: expression of interest") + "&body=" +
            _up.quote("Name:\nEmail:\nAffiliation:\nResearch interests:\nProposal (attach a file if you have one):\n"))
    ext = 'target="_blank" rel="noopener"' if INCUBATOR_FORM else ''
    return ph("Incubator program", "", "", "Grow into AI safety research.",
              "AI Safety Tokyo’s incubator program provides mentorship and support for researchers transitioning into AI safety research.") + f'''<main>
<section class="sec"><div class="wrap">
<div class="dirs-head">
<h2>Research that helps keep AI safe.</h2>
<div>
<p>We believe middle powers like Japan can help pace the race to superintelligence — by working together on shared safety infrastructure and on the diplomacy that keeps frontier AI accountable, so that AI can be deployed safely and integrated into society for everyone’s benefit.</p>
<p>The incubator supports researchers whose work moves us toward that future, whether it is technical, legal, policy or social. Here are some directions we’re especially excited about:</p>
</div>
</div>
<ol class="dirs">
<li><h3>Dangerous-capability evaluations</h3><p>Designing, standardizing and institutionalizing evals for cyber, CBRN, loss-of-control and manipulation risks.</p></li>
<li><h3>Societal resilience</h3><p>Institutional preparedness for AI-enabled cyber and bio threats, economic disruption and job loss — drawing on Japan’s experience of disaster preparation.</p></li>
<li><h3>Common standards &amp; collective action</h3><p>Safety protocols and standards that companies and critical-infrastructure operators can adopt, and ways for them to coordinate to demand standardized safety checks from model providers.</p></li>
<li><h3>Safety conditions for market access</h3><p>How middle powers can use access to their markets to require safety checks, transparency and embedded third-party evaluation.</p></li>
<li><h3>Neutral ground &amp; AI diplomacy</h3><p>Formal and informal channels where middle powers host US–China dialogue and mediate multi-party negotiations.</p></li>
<li><h3>Treaties &amp; nonproliferation</h3><p>International treaties, nonproliferation regimes and verification mechanisms for global governance.</p></li>
</ol>
<p class="dirs-note">Working on something else that fits? We’d still like to hear about it.</p>
<div class="strips">

<article class="strip" id="incubator">
<div class="strip-img"><img src="assets/training/incubator.svg" alt="" width="800" height="600"></div>
<div class="strip-body">
<p class="eye">Mentored projects</p>
<h2>Incubator Program</h2>
<p class="lede">Tell us who you are, what you’d like to work on and, if you have one, share a short proposal.</p>
<p>We’ll get in touch to talk about mentorship and next steps.</p>
<div class="strip-foot"><ul class="tags"><li>Mentorship</li><li>Project support</li><li>Research community</li></ul><a class="btn amber" href="{form}" {ext}>Express your interest →</a></div>
</div>
</article>

</div>
</div></section>
</main>'''

PAGES["incubator.html"] = ("Incubator program · AI Safety Tokyo", "AI Safety Tokyo's incubator program page: a dusk header with the programme description and one strip with a seedling illustration, a description and a button to express interest.", TRAIN_CSS, "incubator", "capacity", incubator)

# ---------------------------------------------------------------- OUTREACH
DRIVE_IDS = {"AI-Safety-Tokyo-Academic-Partnership-Invitation.pdf": "1XKOR18b-KRT2HEX84t3OdEnf59orD5tY", "AI-Safety-Tokyo-Background-Brief.pdf": "1s9Fw26ZWhHFm19G2mW7tg_9OI1gv7_9X", "AI-Safety-Tokyo-Industry-Partnership-Invitation.pdf": "1dUSvVmMdexmODW2yh1GgEZhZKzpxiqbI", "AI-Safety-Tokyo-Press-Release.pdf": "1j7w7ul9GZ5vBkmydDLwgzhwIMFA0tjzW"}
OUTREACH_JS = """<script>
document.querySelectorAll("a.pdf-open").forEach(function (a) {
  a.addEventListener("click", function (e) {
    if (e.metaKey || e.ctrlKey || e.shiftKey || e.button !== 0) return;
    e.preventDefault();
    var w = window.open("", "_blank");
    fetch(a.href).then(function (r) { if (!r.ok) throw 0; return r.blob(); }).then(function (b) {
      var url = URL.createObjectURL(new Blob([b], { type: "application/pdf" }));
      if (w) w.location.href = url; else window.open(url, "_blank");
    }).catch(function () {
      if (w) w.location.href = a.href; else window.open(a.href, "_blank");
    });
  });
});
</script>"""
DOC_KEYS = {"AI-Safety-Tokyo-Academic-Partnership-Invitation.pdf": "academic", "AI-Safety-Tokyo-Background-Brief.pdf": "brief", "AI-Safety-Tokyo-Industry-Partnership-Invitation.pdf": "industry", "AI-Safety-Tokyo-Press-Release.pdf": "press"}
def outreach(ph):
    def strip(id_, img, eye, h2, lede, para, tags, pdf, btn):
        tg = "".join(f"<li>{t}</li>" for t in tags)
        return f'''<article class="strip" id="{id_}">
<div class="strip-img"><img src="{img}" alt="" width="1008" height="672" loading="lazy"></div>
<div class="strip-body">
<p class="eye">{eye}</p>
<h2>{h2}</h2>
<p class="lede">{lede}</p>
<p>{para}</p>
<div class="strip-foot"><ul class="tags">{tg}</ul><a class="btn amber" href="assets/docs/{pdf}" target="_blank" rel="noopener">{btn} ↓</a></div>
</div>
</article>
'''
    body = (
      strip("academic", "assets/outreach/academic.jpg", "Universities &amp; research institutes", "Academic organizations",
            "We help build AI safety coursework, curricula, and research capacity at Japanese institutions.",
            "We support universities with lectures, reading groups and course modules, connect their researchers with the international AI safety community, and organize annual conferences that bring Japan-based researchers together with leading groups abroad — including our 2027 Tokyo conference.",
            ["Coursework &amp; curricula", "Research capacity", "Conferences"], "AI-Safety-Tokyo-Academic-Partnership-Invitation.pdf", "Academic Partnership Invitation")
    + strip("government", "assets/outreach/government.jpg", "Government agencies, embassies &amp; AISIs", "Governmental organizations",
            "We engage policymakers with the international network of AI alignment researchers.",
            "We are developing a briefing series to inform policymakers and ambassadors on AI safety progress. In 2026 we co-organized the International AI Safety Report Briefing and Panel Discussion with the British Embassy Tokyo and the UK AI Security Institute.",
            ["Briefing series", "International network", "Embassies &amp; AISIs"], "AI-Safety-Tokyo-Background-Brief.pdf", "Background brief")
    + strip("private", "assets/outreach/private.jpg", "Industry &amp; critical infrastructure", "Private sector",
            "We collaborate with industry to make AI safer to deploy in the systems Japan depends on.",
            "Together with companies, we develop capacity-building programs for system operators and critical-infrastructure defenders, and work toward common standards, safety protocols and collective action mechanisms.",
            ["Capacity building", "Common standards", "Collective action"], "AI-Safety-Tokyo-Industry-Partnership-Invitation.pdf", "Industry Partnership Invitation")
    + strip("media", "assets/outreach/media.svg", "Journalists &amp; editors", "Media",
            "We help journalists understand the technical progress and risks of AI, so they can communicate them clearly to the public.",
            "We offer background briefings, plain-language explainers, and introductions to researchers and specialists in Japan and abroad.",
            ["Briefings", "Explainers", "Expert introductions"], "AI-Safety-Tokyo-Press-Release.pdf", "Press release")
    )
    return ph("Outreach", "", "", "Connecting Japan to the global AI safety effort.",
              "Weaving researchers, institutions, and decision-makers into one ecosystem — across the technical–policy divide, and across borders. We work with universities, governments, industry and the media to build Japan’s capacity to make advanced AI safe.") + f'''<main>
<section class="sec"><div class="wrap">
<div class="strips">
{body}</div>
</div></section>
</main>'''

PAGES["outreach.html"] = ("Outreach · AI Safety Tokyo", "AI Safety Tokyo's outreach page: four strips for academic organizations, governmental organizations, the private sector and media, each with a photo or illustration, a description and a downloadable one-page PDF.", TRAIN_CSS, "outreach", None, outreach)

# ---------------------------------------------------------------- DOCUMENT VIEWER
VIEWER_CSS = """
.dv{background:#2b2925;min-height:100vh;padding:calc(var(--hdr,64px) + 18px) 0 60px}
.dv-bar{background:#201f1b;border-bottom:1px solid rgba(255,255,255,.08)}
.dv-bar .wrap{display:flex;align-items:center;gap:16px;min-height:58px;flex-wrap:wrap;padding-top:8px;padding-bottom:8px}
.dv-back{color:#d9b77f;text-decoration:none;font-size:14px;white-space:nowrap}
.dv-back:hover{color:#f3cfa6}
.dv-title{flex:1;color:#f4eee5;font-size:16px;font-weight:500;min-width:160px}
.dv-dl{white-space:nowrap}
.dv-pages{display:flex;flex-direction:column;align-items:center;gap:18px;padding:22px 16px 0}
.dv-page{position:relative;width:min(100%,860px);aspect-ratio:210/297;background:#fbfaf7;box-shadow:0 6px 24px rgba(0,0,0,.35)}
.dv-page canvas{position:absolute;inset:0;width:100%;height:100%}
.dv-msg{color:#c9c1b4;text-align:center;padding:60px 20px;font-size:15px}
.dv-msg a{color:#d9b77f}
@media (max-width:600px){.dv-bar .wrap{gap:10px;min-height:0}.dv-title{font-size:14px;min-width:0}.dv .dv-dl{padding:8px 14px;font-size:13px}.dv-pages{padding:14px 10px 0;gap:12px}}
"""
DOCS = {
    "academic": ("AI-Safety-Tokyo-Academic-Partnership-Invitation.pdf", "Academic Partnership Invitation", "academic"),
    "brief": ("AI-Safety-Tokyo-Background-Brief.pdf", "Background brief", "government"),
    "industry": ("AI-Safety-Tokyo-Industry-Partnership-Invitation.pdf", "Industry Partnership Invitation", "private"),
    "press": ("AI-Safety-Tokyo-Press-Release.pdf", "Press release", "media"),
}
def viewer(ph):
    import json as _json
    docs = _json.dumps({k: {"file": "assets/docs/" + f, "title": t, "back": "outreach.html#" + a} for k, (f, t, a) in DOCS.items()})
    return '''<main class="dv">
<div class="dv-bar"><div class="wrap">
<a class="dv-back" id="dv-back" href="outreach.html">← Outreach</a>
<div class="dv-title" id="dv-title">Document</div>
<a class="btn amber dv-dl" id="dv-dl" href="#" download>Download PDF ↓</a>
</div></div>
<div class="dv-pages" id="dv-pages"><p class="dv-msg" id="dv-msg">Loading the document…</p></div>
</main>
<script type="module">
import * as pdfjsLib from "./assets/pdfjs/pdf.min.js";
pdfjsLib.GlobalWorkerOptions.workerSrc = "./assets/pdfjs/pdf.worker.min.js";
const DOCS = ''' + docs + ''';
const box = document.getElementById("dv-pages"), msg = document.getElementById("dv-msg");
let token = 0;
async function show() {
  const key = (location.hash || "").slice(1);
  const d = DOCS[key] || DOCS.academic;
  const my = ++token;
  document.getElementById("dv-title").textContent = d.title;
  document.title = d.title + " · AI Safety Tokyo";
  const dl = document.getElementById("dv-dl"); dl.href = d.file; dl.setAttribute("download", d.file.split("/").pop());
  document.getElementById("dv-back").href = d.back;
  box.replaceChildren(msg); msg.textContent = "Loading the document…";
  try {
    const pdf = await pdfjsLib.getDocument({ url: d.file }).promise;
    if (my !== token) return;
    box.replaceChildren();
    const slots = [];
    for (let i = 1; i <= pdf.numPages; i++) {
      const div = document.createElement("div"); div.className = "dv-page"; div.dataset.n = i;
      box.appendChild(div); slots.push(div);
    }
    const draw = async (div) => {
      if (div.dataset.done) return; div.dataset.done = "1";
      const page = await pdf.getPage(+div.dataset.n);
      const base = page.getViewport({ scale: 1 });
      div.style.aspectRatio = base.width + " / " + base.height;
      const scale = (div.clientWidth * Math.min(window.devicePixelRatio || 1, 2.5)) / base.width;
      const vp = page.getViewport({ scale });
      const c = document.createElement("canvas"); c.width = Math.round(vp.width); c.height = Math.round(vp.height);
      c.setAttribute("role", "img"); c.setAttribute("aria-label", d.title + ", page " + div.dataset.n);
      div.appendChild(c);
      await page.render({ canvasContext: c.getContext("2d"), viewport: vp }).promise;
    };
    const io = new IntersectionObserver((es) => es.forEach(e => { if (e.isIntersecting) draw(e.target); }), { rootMargin: "800px 0px" });
    slots.forEach(s => io.observe(s));
  } catch (e) {
    if (my !== token) return;
    msg.innerHTML = 'The document could not be shown here. <a href="' + d.file + '" download>Download the PDF</a> instead.';
    box.replaceChildren(msg);
  }
}
window.addEventListener("hashchange", show);
show();
</script>'''

PAGES["viewer.html"] = ("Document · AI Safety Tokyo", "A document viewer page that shows one of AI Safety Tokyo's PDFs (invitations, background brief, press release) page by page, with a back link and a download button.", VIEWER_CSS, "outreach", None, viewer)

# ---------------------------------------------------------------- PAST CONFERENCES
CONF_CSS = TRAIN_CSS + """
.strip{grid-template-columns:35% minmax(0,1fr);column-gap:40px}
@media (max-width:860px){.strip{grid-template-columns:minmax(0,1fr)}}
.strip-foot .btns{display:flex;gap:10px;flex-wrap:wrap}
.strip-foot .btn.ghost{background:transparent;box-shadow:inset 0 0 0 1.5px #b8ab97}
.strip-foot .btn.ghost:hover{box-shadow:inset 0 0 0 1.5px #b8ab97,0 0 0 5px rgba(236,160,91,.38)}
.gallery{margin-top:clamp(70px,8vw,110px);padding-top:clamp(30px,4vw,44px);border-top:1px solid rgba(0,0,0,.12)}
.gal-head{display:flex;align-items:center;justify-content:space-between;gap:16px;margin:0 0 18px}
.gallery h3{font-size:clamp(20px,2vw,24px);font-weight:500;margin:0}
.gal-nav{display:flex;align-items:center;gap:10px}
.gal-count{font-size:13px;color:#6f685d;min-width:64px;text-align:right;font-variant-numeric:tabular-nums}
.gal-btn{width:44px;height:44px;border-radius:50%;border:1.5px solid #b8ab97;background:transparent;color:#24221e;font-size:18px;cursor:pointer;transition:background .2s,box-shadow .2s}
.gal-btn:hover{background:#f7f3ec;box-shadow:0 0 0 5px rgba(236,160,91,.3)}
.gal-track{display:grid;grid-auto-flow:column;grid-auto-columns:calc((100% - 28px)/3);gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;outline:none}
.gal-track::-webkit-scrollbar{display:none}
.gal-track img{width:100%;height:auto;aspect-ratio:1.5;object-fit:cover;display:block;border-radius:2px;scroll-snap-align:start;background:#d9d1c4}
@media (max-width:900px){.gal-track{grid-auto-columns:calc((100% - 14px)/2)}}
@media (max-width:560px){.gal-track{grid-auto-columns:100%}}
"""
GAL_IMGS = "\n".join(f'<img src="assets/conference/tais2024/{i:02d}.jpg" alt="TAIS photo {i} of 53" width="840" height="560" loading="lazy" decoding="async">' for i in range(1, 54))
GAL_JS = """<script>
(function () {
  var tr = document.getElementById('gal-track'), cnt = document.getElementById('gal-count');
  if (!tr) return;
  var imgs = tr.querySelectorAll('img'), n = imgs.length;
  function per() { return Math.max(1, Math.round(tr.clientWidth / imgs[0].getBoundingClientRect().width)); }
  function step() { return imgs[1].offsetLeft - imgs[0].offsetLeft; }
  function first() { return Math.round(tr.scrollLeft / step()); }
  function update() { var a = first() + 1, b = Math.min(n, a + per() - 1); cnt.textContent = (a === b ? a : a + '–' + b) + ' / ' + n; }
  function go(d) { var f = first() + d * per(); if (f > n - per()) f = d > 0 && first() >= n - per() ? 0 : n - per(); if (f < 0) f = d < 0 && first() === 0 ? n - per() : 0; tr.scrollTo({ left: f * step(), behavior: 'smooth' }); }
  document.getElementById('gal-prev').onclick = function () { go(-1); restart(); };
  document.getElementById('gal-next').onclick = function () { go(1); restart(); };
  tr.addEventListener('scroll', function () { window.requestAnimationFrame(update); }, { passive: true });
  var timer = null, hold = false;
  var still = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function restart() { clearInterval(timer); if (!still) timer = setInterval(function () { if (!hold && !document.hidden) go(1); }, 4000); }
  ['mouseenter', 'focusin', 'touchstart'].forEach(function (ev) { tr.addEventListener(ev, function () { hold = true; }, { passive: true }); });
  ['mouseleave', 'focusout'].forEach(function (ev) { tr.addEventListener(ev, function () { hold = false; }); });
  tr.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight') { e.preventDefault(); go(1); } if (e.key === 'ArrowLeft') { e.preventDefault(); go(-1); } });
  window.addEventListener('resize', update);
  update(); restart();
})();
</script>"""
def past_conferences(ph):
    ext = 'target="_blank" rel="noopener"'
    return ph("Past conferences", "", "", "Bringing the AI safety field to Tokyo.",
              "Since 2024, AI Safety Tokyo and Noeon Research have co-organized TAIS, the Technical AI Safety Conference: a free, open gathering that connects researchers in Japan with leading AI safety groups from around the world.") + f'''<main>
<section class="sec"><div class="wrap">
<div class="strips">

<article class="strip" id="tais-2025">
<div class="strip-img"><img src="assets/conference/tais2025.jpg" alt="The TAIS logo over cherry blossoms" width="1008" height="672" loading="lazy"></div>
<div class="strip-body">
<p class="eye">April 12, 2025 · Tokyo Midtown, Akasaka</p>
<h2>TAIS 2025</h2>
<p class="lede">A one-day workshop on AI safety, free and open to researchers and professionals at any stage of their career.</p>
<p>Co-organized with Noeon Research, with support from Ashgro and ALIGN. The day was built around two workshops: Ryota Kanai (Araya, ALIGN) on global workspace theory and AI consciousness, and Adam Gleave (FAR.AI) on securing advanced AI. Two poster sessions presented 17 papers, from sparse autoencoders and singular learning theory to AI liability and shutdownable agents, and the day closed with an evening social.</p>
<div class="strip-foot"><ul class="tags"><li>One day</li><li>2 workshops</li><li>17 posters</li></ul><div class="btns"><a class="btn ghost" href="https://www.tais2025.cc/proceedings" {ext}>Proceedings ↗</a><a class="btn amber" href="https://www.tais2025.cc/" {ext}>Website ↗</a></div></div>
</div>
</article>

<article class="strip" id="tais-2024">
<div class="strip-img"><img src="assets/conference/tais2024-hall.jpg" alt="The conference hall at Plaza Heisei before day one of TAIS 2024" width="1008" height="672" loading="lazy"></div>
<div class="strip-body">
<p class="eye">April 5–6, 2024 · Plaza Heisei, Odaiba</p>
<h2>TAIS 2024</h2>
<p class="lede">Our first conference: a two-day, non-archival academic conference run as a lecture series.</p>
<p>Co-organized with Noeon Research, in collaboration with the AI Alignment Network, the AI Industry Foundation, and Reaktor Japan. Eighteen talks covered mechanistic and developmental interpretability, scalable oversight, agent foundations, causal incentives, and artificial life, with speakers from Anthropic, Google DeepMind, the Center for AI Safety, CHAI, MATS, Timaeus, and Araya. Dan Hendrycks gave the keynote on the WMDP benchmark, and the best poster award went jointly to Fazl Barez and Alex Spies.</p>
<div class="strip-foot"><ul class="tags"><li>105 attendees</li><li>18 talks</li><li>~400 livestream viewers</li></ul><div class="btns"><a class="btn ghost" href="https://www.youtube.com/channel/UCKr9-OIxbA4TCJDsySVSUPQ" {ext}>Recordings ↗</a><a class="btn amber" href="https://tais2024.cc/" {ext}>Website ↗</a></div></div>
</div>
</article>

</div>
<div class="gallery">
<div class="gal-head"><h3>Moments from TAIS</h3><div class="gal-nav"><span class="gal-count" id="gal-count" aria-live="polite"></span><button class="gal-btn" id="gal-prev" type="button" aria-label="Previous photos">←</button><button class="gal-btn" id="gal-next" type="button" aria-label="Next photos">→</button></div></div>
<div class="gal-track" id="gal-track" tabindex="0" aria-label="Photos from TAIS">
{GAL_IMGS}
</div>
</div>
</div></section>
</main>
{GAL_JS}'''

PAGES["past-conferences.html"] = ("Past conferences · AI Safety Tokyo", "AI Safety Tokyo's past conferences page: TAIS 2025 and TAIS 2024, each as a strip with a picture, description, figures and links, followed by a small photo gallery from TAIS 2024.", CONF_CSS, "conference", "past-conferences", past_conferences)
