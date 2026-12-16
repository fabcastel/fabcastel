"""Gera dist/gatinha.svg: calendário de contribuições em rosa com uma gatinha passeando."""
import json, os, sys, urllib.request, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from build import svg, face, bow, paw, star, HOT, PINK, INK

q = """query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{
totalContributions weeks{contributionDays{contributionCount weekday date}}}}}}"""
req = urllib.request.Request("https://api.github.com/graphql",
    data=json.dumps({"query": q, "variables": {"u": os.environ["GH_USER"]}}).encode(),
    headers={"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}", "Content-Type": "application/json"})
with urllib.request.urlopen(req) as r:
    cal = json.load(r)["data"]["user"]["contributionsCollection"]["contributionCalendar"]

X0, Y0, P, DUR = 46, 150, 17.2, 24
weeks = cal["weeks"]
total = cal["totalContributions"]
o = [f'<rect width="1000" height="300" rx="28" fill="#FFF1F7" stroke="{PINK}" stroke-width="5"/>',
     f'<text x="46" y="58" font-size="30" fill="{HOT}">Minhas contribuições no último ano</text>']
for i, w in enumerate(weeks):
    for d in w["contributionDays"]:
        x, y, c = X0 + i*P, Y0 + d["weekday"]*P, d["contributionCount"]
        if c:
            t = (x - X0 + 60) / 1060 * DUR  # instante em que a gatinha passa pela coluna
            o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="14" height="14" rx="4" fill="{PINK if c < 3 else HOT}"/>'
                     f'<g class="pop" style="animation-delay:{t-DUR:.2f}s">{star(round(x+7,1), round(y+7,1), 13, 0, "#FFD34E").replace("tw", "st")}</g>')
        else:
            o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="14" height="14" rx="4" fill="#FFDCEA"/>')
FUR = "#B98AA5"
leg = lambda x, dl: f'<path class="leg" style="animation-delay:-{dl}s" d="M{x}-15V-4" stroke="{FUR}" stroke-width="9" stroke-linecap="round"/>'
cat = (f'<path d="M-32-24C-56-26-50-50-60-54" fill="none" stroke="{FUR}" stroke-width="9" stroke-linecap="round"/>'
       f'<rect x="-38" y="-38" width="68" height="28" rx="14" fill="{FUR}"/>{leg(-27,0)}{leg(-13,.25)}{leg(8,.25)}{leg(21,0)}'
       f'<g transform="translate(30 -42) scale(.6)">{face(FUR, "#FFC4DC", 1)}{bow(27,-39,.7,18)}</g>')
o.append(f'<g class="walk"><g transform="translate(0 147)">{cat}</g></g>')
extra = f""".walk{{animation:wk {DUR}s linear infinite}}@keyframes wk{{from{{transform:translateX(-60px)}}to{{transform:translateX(1060px)}}}}
.leg{{animation:lg .5s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:top}}@keyframes lg{{from{{transform:rotate(-20deg)}}to{{transform:rotate(20deg)}}}}
.pop{{opacity:0;animation:pp {DUR}s linear infinite}}@keyframes pp{{0%{{opacity:0}}1%{{opacity:1}}8%{{opacity:0}}100%{{opacity:0}}}}
@media (prefers-reduced-motion:reduce){{.walk{{transform:translateX(860px)}}}}"""
body = f'<clipPath id="k"><rect width="1000" height="300" rx="28"/></clipPath><g clip-path="url(#k)">{"".join(o)}</g>'
(ROOT / "dist").mkdir(exist_ok=True)
(ROOT / "dist/gatinha.svg").write_text(svg(1000, 300, body, extra))
print(total, "contribuições")
