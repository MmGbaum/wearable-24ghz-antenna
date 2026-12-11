#!/usr/bin/env python3
"""Static project site, GitHub Pages ready. Run: python3 build.py  ->  ./site"""
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")

# page file, nav label, local-nav title, sections [(id, label)]
from content import PAGES, BODIES
CSS = r"""
:root{--ink:#1d1d1f;--ink2:#424245;--muted:#6e6e73;--rule:#d2d2d7;--tint:#f5f5f7;--link:#0066cc;--ok:#03a10e;--warn:#bf4800;--w:1024px;--wide:1260px}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-padding-top:116px}
body{margin:0;background:#fff;color:var(--ink);font:17px/1.47059 "SF Pro Text","SF Pro Icons","Helvetica Neue",Helvetica,Arial,sans-serif;letter-spacing:-.022em;-webkit-font-smoothing:antialiased}
a{color:var(--link);text-decoration:none}a:hover{text-decoration:underline}
img{max-width:100%;height:auto;display:block}
/* global nav */
.gn{background:#fafafc;border-bottom:1px solid rgba(0,0,0,.06)}
.gn ul{list-style:none;margin:0 auto;padding:0 22px;max-width:var(--wide);height:44px;display:flex;align-items:center;justify-content:center;gap:4px;overflow-x:auto;scrollbar-width:none}
.bb{background:#1d1d1f}.bb div{max-width:var(--wide);margin:0 auto;padding:0 22px;height:44px;display:flex;align-items:center}.bb a{color:#f5f5f7;font-size:15px;font-weight:600;letter-spacing:-.01em}.bb a:hover{text-decoration:none;color:#fff}
.gn ul::-webkit-scrollbar{display:none}
.gn a{font-size:13px;color:rgba(0,0,0,.8);white-space:nowrap;letter-spacing:-.01em;padding:0 8px}
.gn a:hover{color:#000;text-decoration:none}.gn a.on{color:#000;font-weight:600}
.gn .logo{font-weight:600}
/* local nav */
.top{position:sticky;top:0;z-index:50}
.ln{background:rgba(255,255,255,.82);-webkit-backdrop-filter:saturate(180%) blur(20px);backdrop-filter:saturate(180%) blur(20px);border-bottom:1px solid rgba(0,0,0,.12)}
.ln .in{max-width:var(--w);margin:0 auto;padding:0 22px;height:52px;display:flex;align-items:center;gap:24px}
.ln .t{font:600 21px/1 "SF Pro Display","Helvetica Neue",Helvetica,Arial,sans-serif;letter-spacing:.011em;white-space:nowrap}
.ln nav{margin-left:auto;display:flex;gap:20px;overflow-x:auto;scrollbar-width:none}
.ln nav::-webkit-scrollbar{display:none}
.ln nav a{font-size:12px;color:var(--ink);white-space:nowrap;opacity:.85}
.ln nav a:hover{color:var(--link);text-decoration:none}
@media(max-width:1000px){.gn ul{justify-content:flex-start}}
@media(max-width:833px){.ln .in{height:auto;flex-wrap:wrap;padding:10px 22px;gap:6px}.ln nav{margin-left:0;width:100%;padding-bottom:4px}.ln .t{font-size:19px}}
/* type */
.display,h1,h2,h3,.stat b{font-family:"SF Pro Display","Helvetica Neue",Helvetica,Arial,sans-serif}
.eyebrow{font-size:14px;font-weight:600;letter-spacing:.02em;margin:0 0 10px;color:var(--muted);text-transform:uppercase}
h1{font-size:clamp(36px,5vw,56px);line-height:1.05;letter-spacing:-.015em;font-weight:700;margin:0}
.sub{font-size:clamp(21px,2.4vw,28px);line-height:1.14;font-weight:600;letter-spacing:.007em;margin:14px 0 0;color:var(--ink)}
h2{font-size:clamp(30px,3.4vw,40px);line-height:1.1;letter-spacing:-.003em;font-weight:700;margin:0 0 16px}
h2 .g,h3 .g{color:var(--muted)}
h3{font-size:clamp(21px,2.2vw,26px);line-height:1.15;letter-spacing:.004em;font-weight:600;margin:56px 0 10px}
h4{font-size:19px;font-weight:600;margin:28px 0 6px;letter-spacing:.012em}
p{margin:0 0 16px}
.lead{font-size:clamp(17px,1.7vw,19px);line-height:1.45;color:var(--ink2);font-weight:400;max-width:760px;letter-spacing:-.01em}
.lead b{color:var(--ink);font-weight:600}
.copy{max-width:760px}
.small{font-size:14px;color:var(--muted)}
/* layout */
.band{padding:72px 0}
.band.alt{background:var(--tint)}
.band.dark{background:#000;color:#f5f5f7}.band.dark .lead{color:#a1a1a6}.band.dark .lead b{color:#f5f5f7}
.in{max-width:var(--w);margin:0 auto;padding:0 22px}
.wide{max-width:var(--wide);margin:0 auto;padding:0 22px}
.hero{padding:64px 0 32px;text-align:left}
.heroimg{margin:8px auto 48px;max-height:560px;width:auto}
.hero .lead{margin-top:18px}
.hero img{margin:36px auto 0;max-height:640px;width:auto}
.ctas{margin-top:22px;display:flex;gap:28px;justify-content:center;flex-wrap:wrap;font-size:19px}
.more::after{content:" \203A";font-size:1.15em}
/* tiles */
.grid{display:grid;gap:20px;margin-top:40px}
.g2{grid-template-columns:repeat(2,minmax(0,1fr))}.g3{grid-template-columns:repeat(3,minmax(0,1fr))}.g4{grid-template-columns:repeat(4,minmax(0,1fr))}
@media(max-width:900px){.g3,.g4{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:640px){.g2,.g3,.g4{grid-template-columns:1fr}}
.tile{background:var(--tint);border-radius:28px;padding:36px 34px;overflow:hidden;display:flex;flex-direction:column}
.alt .tile{background:#fff}
.tile h4{margin:0 0 8px;font-size:24px;line-height:1.17;font-weight:700;letter-spacing:.009em}
.tile p{color:var(--ink2);font-size:17px}
.tile img{margin:auto auto 0;padding-top:22px;border-radius:14px}
.tile.link{color:var(--ink);text-decoration:none}.tile.link:hover h4{color:var(--link)}
.tile .num{font-size:12px;font-weight:600;color:var(--muted);letter-spacing:.02em;text-transform:uppercase;margin-bottom:10px}
.stat b{display:block;font-size:clamp(40px,4.4vw,56px);line-height:1.07;font-weight:700;letter-spacing:-.005em}
.stat span{display:block;color:var(--muted);font-size:17px;font-weight:600;margin-top:6px}
.stat{padding:30px 32px}
/* figures */
figure{margin:40px 0 0}
figure img{border-radius:18px;margin:0 auto}
figure.frame img{border:1px solid #e5e5ea;background:#fff}
.eqh{display:flex;justify-content:center;gap:24px;flex-wrap:wrap;margin-top:40px}.eqh figure{margin:0}.eqh img{height:340px;width:auto;max-width:100%;object-fit:contain}@media(max-width:640px){.eqh img{height:auto;width:100%}}
figure.plot img{background:#fff;border:1px solid #e5e5ea;padding:10px}
figure.center img{max-width:640px}
figure.wide img{width:100%;max-width:980px}
figure.wide figcaption,figure.center figcaption{margin-left:auto;margin-right:auto;text-align:center}
figcaption{font-size:14px;line-height:1.43;color:var(--muted);margin-top:12px;max-width:760px;letter-spacing:-.016em}
.grid figure{margin:0}
/* tables */
.tw{overflow-x:auto;margin:32px 0 8px}
table{border-collapse:collapse;width:100%;font-size:15px;line-height:1.4;letter-spacing:-.016em}
th{text-align:left;font-size:12px;font-weight:600;color:var(--muted);padding:10px 16px 10px 0;border-bottom:1px solid var(--ink);white-space:nowrap}
td{padding:14px 16px 14px 0;border-bottom:1px solid var(--rule);vertical-align:top}
td.n,th.n{text-align:right;font-variant-numeric:tabular-nums}
tr.pick td{font-weight:600}
tr.total td{font-weight:700;border-bottom:none}
tr.sel td{background:rgba(3,161,14,.06)}
.ok{color:var(--ok);font-weight:600}.warn{color:var(--warn);font-weight:600}
.badge{display:inline-block;font-size:12px;font-weight:600;border-radius:999px;padding:2px 10px;background:#e8f6ea;color:#0b7a19}
.badge.g{background:#f0f0f3;color:var(--ink2)}
.eq{font:16px/1.5 "SF Mono",ui-monospace,Menlo,Consolas,monospace;background:var(--tint);border-radius:14px;padding:16px 20px;margin:12px 0 20px;overflow-x:auto;letter-spacing:0}
.alt .eq{background:#fff}
.todo{background:#fff8e1;border:1px dashed #e3b341;border-radius:18px;padding:22px 26px;margin:32px 0;color:#5c4400;font-size:15px}
.todo b{display:block;font-size:12px;letter-spacing:.04em;text-transform:uppercase;margin-bottom:6px}
ol.steps{padding-left:22px;max-width:760px}ol.steps li{margin:0 0 10px}
.dl{display:flex;flex-direction:column;gap:0;margin-top:28px}
.dl a,.dl div{display:flex;justify-content:space-between;gap:16px;padding:18px 0;border-bottom:1px solid var(--rule);color:var(--ink)}
.dl span{color:var(--muted);font-size:14px}
.dl a:hover{text-decoration:none}.dl a:hover strong{color:var(--link)}
/* page footer nav */
.pn{display:flex;justify-content:space-between;gap:16px;font-size:17px;padding:40px 0}
.pn a{font-weight:500}
/* footer */
footer{background:var(--tint);color:var(--muted);font-size:12px;line-height:1.34;padding:24px 0 30px}
footer .in{display:block}
footer .cols{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px 24px;padding:20px 0}
@media(max-width:833px){footer .cols{grid-template-columns:repeat(2,minmax(0,1fr))}}
footer h5{margin:0 0 8px;font-size:12px;color:var(--ink);font-weight:600}
footer ul{list-style:none;margin:0;padding:0}footer li{margin:0 0 7px}
footer a{color:var(--ink2)}
footer .legal{padding-top:14px}
.tex{background:var(--tint);border-radius:14px;padding:6px 20px;margin:12px 0 20px;overflow-x:auto;font-size:15px}
.alt .tex{background:#fff}
.tex .katex-display{margin:.8em 0}
video.anim{width:100%;max-width:960px;display:block;margin:0 auto;border-radius:18px;background:#fff}
/* home */
.home-hero{background:var(--tint);text-align:center;padding:72px 0 0;overflow:hidden}
.home-hero h1{font-size:clamp(40px,5.6vw,64px)}
.home-hero .lead{margin:16px auto 0;max-width:680px}
.home-hero img{width:100%;max-width:1600px;margin:24px auto 0;display:block}
.hl{padding:80px 0 64px;overflow:hidden}
.hl h2{margin-bottom:28px}
.track{display:flex;gap:20px;overflow-x:auto;scroll-snap-type:x mandatory;scroll-padding-left:max(22px,calc((100vw - var(--wide))/2 + 22px));padding:0 max(22px,calc((100vw - var(--wide))/2 + 22px));scrollbar-width:none;-webkit-overflow-scrolling:touch}
.track::-webkit-scrollbar{display:none}
.card{flex:0 0 min(78vw,1000px);height:min(62vw,560px);background:var(--tint);border-radius:28px;scroll-snap-align:start;position:relative;overflow:hidden;display:flex;flex-direction:column}
.card p{margin:0;padding:34px 40px 0;font-size:clamp(19px,1.9vw,24px);line-height:1.25;font-weight:600;letter-spacing:.004em;max-width:640px;color:var(--ink)}
.card .media{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;padding:18px 40px 30px}
.card .media img,.card .media video{max-width:100%;max-height:100%;object-fit:contain;mix-blend-mode:multiply;border-radius:12px}
.card .media img.photo{mix-blend-mode:normal}
.card .stats{justify-content:space-around;align-items:center;gap:24px;flex-wrap:wrap}.stats div{display:flex;flex-direction:column;align-items:center;text-align:center}.stats b{font:700 clamp(34px,4.4vw,58px)/1.05 "SF Pro Display","Helvetica Neue",Helvetica,Arial,sans-serif;letter-spacing:-.02em;color:var(--ink);white-space:nowrap}.stats span{margin-top:10px;font-size:clamp(14px,1.4vw,17px);color:#6e6e73}@media(max-width:833px){.card .stats{flex-direction:column;justify-content:center;gap:28px}}
.dots{display:flex;justify-content:center;gap:10px;margin-top:26px}
.dots button{width:8px;height:8px;border-radius:8px;border:0;padding:0;background:#c7c7cc;cursor:pointer;transition:width .25s,background .25s}
.dots button.on{width:34px;background:#1d1d1f}
.closer{padding:64px 0 80px}
.closer h2{margin-bottom:28px}
.panel{background:var(--tint);border-radius:28px;display:grid;grid-template-columns:minmax(260px,380px) 1fr;gap:32px;padding:32px;min-height:620px}
.picks{display:flex;flex-direction:column;gap:12px;margin:0;padding:0;list-style:none}
.picks a{display:flex;align-items:center;justify-content:space-between;gap:16px;background:#fff;border-radius:18px;padding:20px 22px;color:var(--ink);font-size:19px;font-weight:600;letter-spacing:.012em;line-height:1.2;border:2px solid transparent}
.picks a:hover,.picks a:focus-visible,.picks a.on{text-decoration:none;border-color:#1d1d1f}
.picks a:focus-visible{outline:none}
.picks .go{flex:0 0 28px;display:block}.picks .lbl{display:flex;align-items:baseline;gap:14px}.picks .num{color:#86868b;font-variant-numeric:tabular-nums;min-width:12px}
.stage{position:relative;border-radius:22px;background:#fff;overflow:hidden;min-height:420px}
.stage img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;padding:24px;opacity:0;transition:opacity .45s ease}
.stage img.on{opacity:1}
.panel.nostage{display:block;min-height:0}
.panel.nostage .picks{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
@media(max-width:833px){.panel.nostage .picks{grid-template-columns:1fr}.panel{grid-template-columns:1fr;padding:18px}.stage{order:-1;min-height:280px}.card{flex-basis:86vw;height:120vw}.card p{padding:24px 24px 0}.card .media{padding:12px 20px 22px}}
@media print{.gn,.ln{position:static}.band{padding:40px 0}}
"""

def esc_title(t):
    return t.replace("&amp;", "&").replace("&rsquo;", "'")

def page(i, body):
    fname, label, title, secs = PAGES[i]
    gn = "".join(
        f'<li><a href="{f}"{" class=on" if f == fname else ""}>{l}</a></li>' for f, l, *_ in PAGES[1:])
    ln = "".join(f'<a href="#{sid}">{lab}</a>' for sid, lab in secs)
    prev_l = f'<a href="{PAGES[i-1][0]}">&lsaquo; {PAGES[i-1][1]}</a>' if i > 0 else "<span></span>"
    next_l = f'<a href="{PAGES[i+1][0]}">{PAGES[i+1][1]} &rsaquo;</a>' if i < len(PAGES) - 1 else "<span></span>"
    cols = []
    groups = [PAGES[0:2], PAGES[2:4], PAGES[4:6], PAGES[6:8]]
    for g in groups:
        c = ""
        for f, l, t, s in g:
            c += f'<h5><a href="{f}">{l}</a></h5><ul>' + "".join(f'<li><a href="{f}#{sid}">{lab}</a></li>' for sid, lab in s) + "</ul>"
        cols.append(f"<div>{c}</div>")
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc_title(title)} &middot; 24 GHz Wearable Patch Antenna &middot; CCNY Group 4</title>
<meta name="description" content="Senior design project, The City College of New York: a 2x2 patch antenna array at 24 GHz on Rogers RO4350B in a 3D-printed wearable enclosure.">
<meta name="claude:search" content="Project website for a student-built 24 GHz wearable patch antenna array (CCNY senior design, Group 4). Clean product-page style with large headlines, tiles, figures and spec tables. Pages: project overview, requirements and trade studies, step-by-step HFSS validation and squint fix, final antenna dimensions and files, 3D-printed base with connector clamp and snap cover, testing at General Dynamics, manufacturing and cost, and a concept for what comes next.">
<link rel="stylesheet" href="katex/katex.min.css">
<link rel="stylesheet" href="style.css">
</head>
<body>
<div class="bb"><div><a href="index.html">Wearable 24 GHz Antenna</a></div></div>
<div class="top"><header class="gn"><ul>{gn}</ul></header>
{"" if fname == "index.html" else f'<div class="ln"><div class="in"><span class="t">{title}</span><nav>{ln}</nav></div></div>'}</div>
<main>
{body}
{"" if fname == "index.html" else f'<div class="in"><div class="pn">{prev_l}{next_l}</div></div>'}
</main>
<footer><div class="in">
<div class="cols">{"".join(cols)}</div>
</div></footer>
</body>
</html>
"""
    with open(os.path.join(OUT, fname), "w") as f:
        f.write(html)

def fig(src, cap="", cls=""):
    c = f' class="{cls}"' if cls else ""
    cap_html = f"<figcaption>{cap}</figcaption>" if cap else ""
    alt = cap.split(".")[0].replace('"', "") if cap else ""
    return f'<figure{c}><img src="img/{src}" alt="{alt}" loading="lazy">{cap_html}</figure>'

def table(head, rows, num=(), cls=""):
    th = "".join(f'<th{" class=n" if i in num else ""}>{h}</th>' for i, h in enumerate(head))
    body = ""
    for r in rows:
        rc = ""
        if isinstance(r, tuple):
            rc, r = f' class="{r[0]}"', r[1]
        body += f"<tr{rc}>" + "".join(f'<td{" class=n" if i in num else ""}>{c}</td>' for i, c in enumerate(r)) + "</tr>"
    c = f' class="{cls}"' if cls else ""
    return f'<div class="tw"><table{c}><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'

def todo(what):
    return f'<div class="todo"><b>To add</b>{what}</div>'

MET = '<span class="ok">Met</span>'
OPEN = '<span class="warn">Not tested</span>'
POSSIBLE = '<span class="warn">Possibly met</span>'
if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "style.css"), "w") as f:
        f.write(CSS)
    open(os.path.join(OUT, ".nojekyll"), "w").close()
    for i, (fname, *_r) in enumerate(PAGES):
        page(i, BODIES[fname[:-5]](fig, table, todo, MET, OPEN))
    # old URLs from earlier drafts of the report keep working
    redirects = {"history.html": "design.html#trade-studies", "simulation.html": "architecture.html#validation",
                 "drawings.html": "antenna.html#files", "enclosure.html": "base.html", "fabrication.html": "manufacturing.html"}
    for old, new in redirects.items():
        with open(os.path.join(OUT, old), "w") as f:
            f.write(f'<!DOCTYPE html><meta charset="utf-8"><meta http-equiv="refresh" content="0; url={new}"><link rel="canonical" href="{new}"><a href="{new}">Moved</a>')
    with open(os.path.join(OUT, "README.md"), "w") as f:
        f.write("# 24 GHz Wearable Patch Antenna\n\nProject website for CCNY Senior Design Group 4. Static HTML, served by GitHub Pages from the repository root.\n")
    print("built", len(PAGES), "pages")
