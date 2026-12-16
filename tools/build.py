"""Gera as artes do perfil (assets/*.svg). Rode: python3 tools/build.py"""
import base64, re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
T, A = R/"tools", R/"assets"
b64 = lambda p: base64.b64encode((T/p).read_bytes()).decode()
FONT = '@font-face{font-family:F;src:url(data:font/woff2;base64,%s) format("woff2")}text{font-family:F,"Trebuchet MS",sans-serif;font-weight:600}' % b64("fredoka.woff2")
MONO = FONT.replace("fredoka","x").replace(b64("fredoka.woff2"), b64("jetbrains.woff2")).replace('"Trebuchet MS",sans-serif', '"JetBrains Mono",Consolas,monospace').replace("font-weight:600","font-weight:700")
INK, HOT, PINK = "#6B2148", "#E8478F", "#FF8FBD"
CSS = """
.tw{animation:tw 2.8s ease-in-out infinite;transform-box:fill-box;transform-origin:center}
@keyframes tw{0%,100%{opacity:.15;transform:scale(.4)}50%{opacity:1;transform:scale(1)}}
.bl{animation:bl 4.6s infinite;transform-box:fill-box;transform-origin:center}
@keyframes bl{0%,93%,100%{transform:scaleY(1)}96%{transform:scaleY(.1)}}
.cur{stroke-dasharray:.1 46;animation:cur 1.5s linear infinite}
@keyframes cur{to{stroke-dashoffset:-46.1}}
.glow{animation:gl 1.5s ease-in-out infinite}
@keyframes gl{0%,100%{opacity:.25}50%{opacity:.85}}
.tail{animation:tl 2.6s ease-in-out infinite alternate}
@keyframes tl{from{transform:rotate(-7deg)}to{transform:rotate(9deg)}}
.bat{animation:bt 1.3s ease-in-out infinite alternate}
@keyframes bt{from{transform:rotate(0)}to{transform:rotate(-22deg)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""
def star(x, y, r, d=0, c="#fff"):
    k = r*.2
    return (f'<path class="tw" style="animation-delay:-{d}s" fill="{c}" d="M{x} {y-r}Q{x+k} {y-k} {x+r} {y}Q{x+k} {y+k} {x} {y+r}'
            f'Q{x-k} {y+k} {x-r} {y}Q{x-k} {y-k} {x} {y-r}Z"/>')
def bow(x, y, s, rot=0, c=HOT):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path fill="{c}" d="M0 0C-8-15-27-18-27-8V8C-27 18-8 15 0 0ZM0 0C8-15 27-18 27-8V8C27 18 8 15 0 0Z"/>'
            f'<circle r="6.5" fill="#FFD3E5"/></g>')
def face(fur, inner, d):
    """cabeca de gato centrada em 0,0, uns 92 de largura"""
    return (f'<path fill="{fur}" d="M-42-10L-39-49Q-37-55-31-51L-13-37Q0-40 13-37L31-51Q37-55 39-49L42-10Q48 8 39 20Q26 36 0 36Q-26 36-39 20Q-48 8-42-10Z"/>'
            f'<path fill="{inner}" d="M-34-28L-33-42L-21-34ZM34-28L33-42L21-34Z"/>'
            f'<g class="bl" style="animation-delay:-{d}s" fill="{INK}"><ellipse cx="-18" cy="3" rx="5" ry="6.5"/><ellipse cx="18" cy="3" rx="5" ry="6.5"/><circle cx="-16" cy="0" r="1.9" fill="#fff"/><circle cx="20" cy="0" r="1.9" fill="#fff"/></g>'
            f'<ellipse cx="-28" cy="15" rx="6.5" ry="4" fill="{PINK}" opacity=".75"/><ellipse cx="28" cy="15" rx="6.5" ry="4" fill="{PINK}" opacity=".75"/>'
            f'<path fill="{HOT}" d="M-4 11H4L0 15.5Z"/><path d="M-7 18Q-3.5 23 0 17Q3.5 23 7 18" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"/>'
            f'<path d="M-37 8L-52 5M-37 14L-52 16M37 8L52 5M37 14L52 16" stroke="{INK}" stroke-width="1.6" stroke-linecap="round" opacity=".55"/>')
def paw(x, y, s, c, o=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" fill="{c}" opacity="{o}"><path d="M0 0C7 0 12 7 10 12C8 17 3 14 0 14S-8 17-10 12C-12 7-7 0 0 0Z"/>'
            '<ellipse cx="-11" cy="-1" rx="3.6" ry="5" transform="rotate(-25 -11 -1)"/><ellipse cx="-4.5" cy="-7" rx="3.7" ry="5.2"/><ellipse cx="4.5" cy="-7" rx="3.7" ry="5.2"/><ellipse cx="11" cy="-1" rx="3.6" ry="5" transform="rotate(25 11 -1)"/></g>')
def svg(w, h, body, extra="", font=None):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><style>{font or FONT}{CSS}{extra}</style>{body}</svg>'

# ---------- banner (sem fundo; funciona no tema claro e no escuro) ----------
Y = 306
wire = f'M8 {Y}H300l8-15 15 30 15-30 15 30 15-30 15 30 8-15H938V232'
traces = "".join(f'<path d="{d}"/>' for d in ["M996 30H880l-14 14H800","M996 58H930l-26 26H880"])
pads = "".join(f'<circle cx="{x}" cy="{y}" r="6"/>' for x,y in [(794,44),(874,84)])
b = [f'<g fill="none" stroke="{PINK}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round" opacity=".6">{traces}{pads}</g>']
b.append(f'<text x="10" y="52" font-size="25" fill="{PINK}">fab@gipar:~$ whoami</text>'
         f'<text x="8" y="132" font-size="74" fill="{HOT}" stroke="{HOT}" stroke-width="3.5" stroke-linejoin="round" textLength="650" lengthAdjust="spacingAndGlyphs">Fabrícia Astrid</text><rect class="caret" x="672" y="76" width="30" height="60" fill="{HOT}"/>'
         f'<text x="10" y="186" font-size="29" fill="{HOT}">&gt; Engenharia Elétrica · IFBA</text>'
         f'<text x="10" y="226" font-size="29" fill="{HOT}">&gt; Robótica · GIPAR</text>')
b.append(f'<path d="{wire}" fill="none" stroke="{HOT}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/><path class="cur" d="{wire}" fill="none" stroke="#FFD34E" stroke-width="10" stroke-linecap="round"/>')
# lampada coracao
b.append(f'<g transform="translate(938 206)"><circle class="glow" r="50" cy="-12" fill="#FFD34E" fill-opacity=".45"/><path d="M0 14C-40-10-28-42-9-38Q-2-37 0-29Q2-37 9-38C28-42 40-10 0 14Z" fill="{HOT}"/><path d="M-17-19Q-17-28-9-29" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/><rect x="-9" y="11" width="18" height="17" rx="4" fill="{PINK}"/><path d="M-9 19.500H9" stroke="{HOT}" stroke-width="2.500"/></g>')
# gata sentada no fio
W, S = "#FFE3EF", "#FFC4DC"
b.append(f'<g transform="translate(800 {Y})"><g class="tail" style="transform-origin:34px -12px"><path d="M30-12C74-8 84-40 66-58" fill="none" stroke="{W}" stroke-width="15" stroke-linecap="round"/><path d="M71-50L66-58" stroke="{PINK}" stroke-width="15" stroke-linecap="round"/></g>'
         f'<path d="M-36 0C-46-46-28-84 0-84S46-46 36 0Z" fill="{W}"/><ellipse cx="0" cy="-30" rx="19" ry="25" fill="{S}"/><ellipse cx="-15" cy="-4" rx="14" ry="8" fill="{W}" stroke="{S}" stroke-width="2.500"/><ellipse cx="15" cy="-4" rx="14" ry="8" fill="{W}" stroke="{S}" stroke-width="2.500"/>'
         f'<g transform="translate(0 -104) scale(1.12)">{face(W, PINK, 0)}{bow(27,-39,.62,18)}</g></g>')
# gatinho com novelo-bobina
G = "#B98AA5"
b.append(f'<g transform="translate(590 {Y})"><path d="M-44-4C-74-2-76-30-62-38" fill="none" stroke="{G}" stroke-width="11" stroke-linecap="round"/><path d="M-50 0C-54-38-22-46 4-42S34-18 32 0Z" fill="{G}"/><ellipse cx="-30" cy="-4" rx="14" ry="7" fill="#CFA6BD"/>'
         f'<g transform="translate(14 -44) scale(.82)">{face(G, "#FFC4DC", 2.1)}</g><g class="bat" style="transform-origin:26px -10px"><path d="M26-9L52-17" stroke="#CFA6BD" stroke-width="13" stroke-linecap="round"/></g>'
         f'<g transform="translate(84 -25)"><circle r="24" fill="{HOT}"/><g fill="none" stroke="#FFC4DC" stroke-width="3.200" stroke-linecap="round"><path d="M-20-8Q0-24 19-10M-23 2Q0-14 23 0M-21 11Q0-4 21 10M-13 19Q0 9 13 19"/></g></g></g>')
for a in [(700,44,12,0,PINK),(716,186,11,1.3,PINK),(880,180,12,.9,"#FFD34E"),(660,220,8,.2,HOT),(970,120,9,2.5,HOT),(470,262,9,1.1,PINK)]: b.append(star(*a))
(A/"faixa.svg").write_text(svg(1000, 345, "".join(b), ".caret{animation:ct 1.1s steps(1) infinite}@keyframes ct{50%{opacity:0}}", MONO))

# ---------- digitacao ----------
PH = ["ROS 2 · Gazebo · Python · C++", "Projetos em QiBuilder e Revit", "Pesquisa em robótica no GIPAR", "Projeto em parceria com a Embrapii"]
D, n, o = 14.0, len(PH), []
for i, t in enumerate(PH):
    w = len(t)*13.2; x = (600-w)/2; s = i/n; k = [s, s+.1, s+.205, s+.235]
    kt = "0;" + ";".join(f"{v:.4f}" for v in k) + ";1"
    an = lambda attr, a, z: f'<animate attributeName="{attr}" dur="{D}s" repeatCount="indefinite" values="{a};{a};{z};{z};{a};{a}" keyTimes="{kt}"/>'
    o.append(f'<clipPath id="c{i}"><rect x="{x:.1f}" width="0" height="42">{an("width",0,round(w+2,1))}</rect></clipPath>'
             f'<text x="{x:.1f}" y="28" textLength="{w:.1f}" lengthAdjust="spacingAndGlyphs" clip-path="url(#c{i})">{t}</text>'
             f'<g opacity="0"><rect x="-8" y="10" width="11" height="23" fill="{HOT}"/><animateTransform attributeName="transform" type="translate" dur="{D}s" repeatCount="indefinite" values="{x+12:.1f};{x+12:.1f};{x+w+12:.1f};{x+w+12:.1f};{x+12:.1f};{x+12:.1f}" keyTimes="{kt}"/>'
             f'<animate attributeName="opacity" calcMode="discrete" dur="{D}s" repeatCount="indefinite" values="0;1;0" keyTimes="0;{k[0]:.4f};{k[3]:.4f}"/></g>')
(A/"terminal.svg").write_text(svg(600, 42, "".join(o), f"text{{font-size:22px;fill:{HOT}}}", MONO))

# ---------- divisoria ----------
p = "M0 24H330l6-11 12 22 12-22 12 22 12-22 12 22 6-11H598l6-11 12 22 12-22 12 22 12-22 12 22 6-11H1000"
(A/"divider.svg").write_text(svg(1000, 48, f'<path d="{p}" fill="none" stroke="{PINK}" stroke-width="3.500" stroke-linejoin="round"/><path class="cur" d="{p}" fill="none" stroke="{HOT}" stroke-width="7" stroke-linecap="round"/>'
    + paw(500,18,1.05,HOT) + star(455,12,8,.3,PINK) + star(545,34,8,1.4,PINK)))

# ---------- ferramentas que nao existem no skillicons.dev, no mesmo formato ----------
gz = re.search(r"<svg[^>]*>(.*)</svg>", (T/"gazebo.svg").read_text(), re.S).group(1)
tools = {"gazebo": f'<g transform="translate(40 40) scale(1.375)">{gz}</g>',
         "qibuilder": f'<image href="data:image/png;base64,{b64("qibuilder.png")}" x="44" y="40" width="168" height="176"/>',
         "revit": f'<path transform="translate(50 50) scale(6.5)" fill="#3D8BFF" d="{re.search(r' d="([^"]+)"', (T/"revit.svg").read_text()).group(1)}"/>'}
for n, g in tools.items():
    (A/f"{n}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 256 256"><rect width="256" height="256" rx="60" fill="#242938"/>{g}</svg>')
