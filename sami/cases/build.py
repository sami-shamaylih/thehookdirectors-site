import html, pathlib
H = pathlib.Path(__file__).parent
exec((H / "_css.py").read_text())
CSS += """
.mp{background:var(--ink);color:#fff;border:0}.mp .lab{color:#ffffff80}
.plg{display:grid;grid-template-columns:repeat(2,1fr);gap:1px;background:#ffffff1f;border-radius:22px;overflow:hidden;margin-top:40px}
.pl{background:#151517;padding:28px}.pl em{display:block;font:500 12px var(--M);font-style:normal;color:var(--acc);text-transform:uppercase;letter-spacing:.05em;margin-bottom:12px}
.pl div{color:#ffffffd9;font-size:16px}.pl b{color:#fff}.pl ul{margin:8px 0 0 18px}.pl li{margin:4px 0}
.note{display:flex;gap:12px;align-items:flex-start;margin-top:26px;padding:16px 20px;border:1px dashed #cfcfcb;border-radius:16px;color:#3a3a3e;font-size:15px;max-width:70ch}
.note:before{content:"+";flex:none;display:grid;place-items:center;width:24px;height:24px;border-radius:50%;background:var(--acc);font-weight:700;color:var(--ink)}
.sub{color:var(--soft);margin-top:10px}
.mt{margin:0}.mt>div{height:100%;min-height:260px;border-radius:18px;background:var(--ink);color:#fff;padding:28px;display:flex;flex-direction:column;justify-content:flex-end;gap:10px;position:relative;overflow:hidden}
.mt b{font:300 clamp(30px,3.4vw,44px)/1 var(--D);letter-spacing:-.03em;color:var(--acc)}.mt p{color:#ffffffc7;font-size:15px;line-height:1.5}
.stk{position:absolute;top:26px;right:26px;width:74px;height:90px}.stk i{position:absolute;inset:0;border-radius:10px;border:1.5px solid #ffffff55;background:#1c1c1f}
.stk i:nth-child(1){transform:rotate(-10deg) translate(-10px,4px)}.stk i:nth-child(2){transform:rotate(6deg) translate(8px,2px)}.stk i:nth-child(3){border-color:var(--acc);background:#232326}
.more{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:22px}.more a{display:block;text-decoration:none;border:1px solid var(--line);border-radius:16px;padding:16px 18px}.more a:hover{background:var(--tint)}.more em{display:block;font:500 11px var(--M);font-style:normal;color:var(--soft);text-transform:uppercase}.more b{display:block;margin-top:4px;font-family:var(--D);font-size:20px;letter-spacing:-.02em}
.lk{display:flex;gap:10px;flex-wrap:wrap;margin-top:18px}.lk a{text-decoration:none;font-weight:600;font-size:14px;padding:10px 16px;border-radius:999px;background:var(--ink);color:#fff}.lk a+a{background:transparent;color:var(--ink);border:1px solid #cfcfcb}
@media(max-width:860px){.plg{grid-template-columns:1fr}.more{grid-template-columns:1fr}}
"""
e = html.escape
exec((H / "_wr_sp.py").read_text())
exec((H / "_data.py").read_text())
ALL = [CAB, ODY, WADI, SOUND, STARTUP, HIVE, KULUUD, SCLINIC, SHEEN, TASDEER, PAUSE, USAID, MARTECH, TAJROBA, FARAH, HAIRBALL, CONNECTED, BASE360, COUCH]
DEFNOTE = "The campaign ran a full set of statics, videos and stories in rotation. These are a few of them."

PH2 = '@media(max-width:520px){.gal{grid-template-columns:repeat(2,1fr)!important;gap:14px 10px!important}.gal figcaption{font-size:13px!important}}'

def page(d, i):
    nm = "".join(f"<div><b>{a}</b><small>{e(b)}</small></div>" for a, b in d["nums"])
    fc = "".join(f"<div><em>{e(a)}</em><strong>{e(b)}</strong></div>" for a, b in d["facts"])
    sp = "".join(f'<div class="st" style="background:#fff"><i>0{j+1}</i><h3>{e(a)}</h3><p>{e(b)}</p></div>' for j, (a, b) in enumerate(d["steps"]))
    fig = lambda xs: "".join(f'<figure><img src="img/{a}" alt="{e(b)}" loading="lazy"><figcaption>{e(b)}</figcaption></figure>' for a, b in xs)
    fn = '<i>→</i>'.join(f'<span class="{"hl" if j == len(d["funnel"]) - 1 else ""}">{e(x)}</span>' for j, x in enumerate(d["funnel"]))
    pl = "".join(f'<div class="pl"><em>{e(a)}</em><div>{b}</div></div>' for a, b in d["plan"])
    ad = "".join(f'<div class="pl"><em>{e(a)}</em><div>{b}</div></div>' for a, b in d.get("ads", []))
    ad = f'<section class="mp"><div class="w"><span class="lab">{d.get("adslab","The ads")}</span><h2>{d.get("adshead","Paid ads & <b>targeting</b>")}</h2><div class="plg">{ad}</div></div></section>' if ad else ""
    if d.get("screens"): ad += f'<section class="scr"><div class="w"><span class="lab">The screens</span><h2>Inside <b>the app</b></h2><div class="gal" style="--n:4">{fig(d["screens"])}</div></div></section>'
    sk = "".join(f"<li>{e(x)}</li>" for x in d["shows"])
    tg = "".join(f"<span>{e(x)}</span>" for x in d["tags"])
    lk = ("<div class=\"lk\">" + "".join(f'<a href="{u}" target="_blank" rel="noopener">{e(t)} ↗</a>' for t, u in d["links"]) + "</div>") if d.get("links") else ""
    gal = d.get("gal", [])
    n = d.get("galn", min(3, max(1, len(gal))))
    note = d.get("note", DEFNOTE)
    tile = (f'<figure class="mt"><div><span class="stk"><i></i><i></i><i></i></span><b>{e(d.get("morehead","+ many more"))}</b><p>{e(note)}</p></div></figure>') if note else ""
    if note and len(gal) < 3: n = len(gal) + 1
    creative = (f'<section><div class="w"><span class="lab">The creative</span><h2>{d.get("galtitle","A look at the <b>ads</b>")}</h2>'
                f'<p class="sub">{e(d.get("galsub","A sample from the campaign, not the full set."))}</p>'
                f'<div class="gal" style="--n:{n}">{fig(gal)}{tile}</div></div></section>') if gal else ""
    if d.get("gal2"): creative += f'<section class="g2"><div class="w"><h2>{d["gal2title"]}</h2><p class="sub">{e(d["gal2sub"])}</p><div class="gal" style="--n:{len(d["gal2"])}">{fig(d["gal2"])}</div></div></section>'
    proof = d.get("proof", [])
    others = [ALL[(i + k) % len(ALL)] for k in (1, 2, 3)]
    more = "".join(f'<a href="{x["slug"]}.html"><em>{e(x["kicker"])}</em><b>{e(x["title"])}</b></a>' for x in others)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow"><title>{e(d['title'])} · Case study · Sami Shamaylih</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@200;300;600&family=Inter:wght@400;600&family=JetBrains+Mono:wght@500&display=swap" rel="stylesheet">
<style>{CSS}{PH2 if d.get('screens') or d.get('two') else ''}</style></head><body>
<nav><div class="w"><a href="../#work">← Sami Shamaylih</a><a class="cv" href="../Sami_Shamaylih_CV.pdf" target="_blank" rel="noopener">CV</a></div></nav>
<header class="w hero"><div><span class="lab">Case study · {e(d['kicker'])}</span><h1>{d['h1']}</h1><p>{e(d['lede'])}</p><div class="tags">{tg}</div>{lk}</div><img src="img/{d['hero']}" alt="{e(d['title'])}"></header>
<div class="nums"><div class="w">{nm}</div></div>
<section><div class="w two"><div><span class="lab">The brief</span><h2>What it <b>had to do</b></h2></div><div class="body">{d['brief']}<div class="facts">{fc}</div></div></div></section>
<section><div class="w two"><div><span class="lab">The challenge</span><h2>The <b>hard part</b></h2></div><div class="body">{d['challenge']}</div></div></section>
<section style="background:var(--tint)"><div class="w"><span class="lab">The approach</span><h2>{d.get('approach','How I <b>ran it</b>')}</h2><div class="steps">{sp}</div><div class="funnel">{fn}</div></div></section>
{ad}<section class="mp"><div class="w"><span class="lab">{d.get("planlab","The plan")}</span><h2>{d.get("planhead","The <b>planning</b> behind it")}</h2><div class="plg">{pl}</div></div></section>
{creative}
<section><div class="w"><span class="lab">{d.get("reslab","The results")}</span><h2>{d['rtitle']}</h2><div class="body" style="max-width:62ch;margin-top:20px">{d['rtext']}</div>{('<div class="gal" style="--n:' + str(d.get("proofn", 2)) + '">' + fig(proof) + '</div>') if proof else ''}</div></section>
<section><div class="w two"><div><span class="lab">What it shows</span><h2>Why it <b>matters</b></h2></div><ul class="sk">{sk}</ul></div></section>
<section><div class="w"><span class="lab">More case studies</span><div class="more">{more}</div></div></section>
<section class="end"><div class="w"><span class="lab" style="color:#ffffff80">Next</span><h2>{d.get('endh','Want results like this?')}</h2><div class="b"><a href="../#contact">Get in touch</a><a class="alt" href="../#work">See more work</a></div></div></section>
</body></html>"""

for i, d in enumerate(ALL):
    (H / f"{d['slug']}.html").write_text(page(d, i))
print(len(ALL), "pages:", " ".join(d["slug"] for d in ALL))
