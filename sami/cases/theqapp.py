# builds cases/theqapp.html (same look as the other concept case studies)
import pathlib, re, html
H = pathlib.Path(__file__).parent
css = "".join(re.findall(r"<style>(.*?)</style>", (H/"yallatte.html").read_text(), re.S))
css += """
:root{--pi:#fbeceb;--ch:#e8364f;--cd:#14162b}
.ad3{display:grid;grid-template-columns:.7fr 1.3fr;gap:clamp(28px,5vw,72px);align-items:start;margin-top:36px}
.ad3 .ph{margin:0 auto}.ad3 .facts{margin-top:0}
.ad3 .lk2{display:inline-block;margin-top:14px;font-weight:600;font-size:14px}
.tb{width:100%;border-collapse:collapse;margin-top:28px;font-size:15px}.tb th,.tb td{text-align:left;padding:13px 12px;border-bottom:1px solid var(--line);vertical-align:top}.tb th{font:500 11px var(--M);text-transform:uppercase;color:var(--soft)}
.sws div{color:#14162b}
[dir=rtl]{unicode-bidi:isolate}
@media(max-width:860px){.ad3{grid-template-columns:1fr}}
"""
def facts(xs): return '<div class="facts">'+"".join(f"<div><em>{a}</em><strong>{b}</strong></div>" for a,b in xs)+"</div>"
def board(k, xs): return '<div class="board">'+"".join(f'<figure><img src="img/q-{k}-{i}.jpg" alt="{html.escape(b)}" loading="lazy"><em>{a}</em><b>{b}</b></figure>' for i,(a,b) in enumerate(xs,1))+"</div>"
def ad(id, no, title, big, vid, poster, fx, frames, extra="", tint=False):
    bg = ' style="background:var(--tint)"' if tint else ""
    return f'''<section id="{id}"{bg}><div class="w"><span class="lab">{no}</span><h2>{title}</h2>
<div class="ad3"><div class="ph"><video src="../media/{vid}" poster="../media/{poster}" controls playsinline preload="none"></video><small>Concept ad · tap for sound</small></div>
<div><p class="big">{big}</p><div style="margin-top:28px">{facts(fx)}</div>{extra}</div></div>{board(id, frames)}</div></section>'''

body = ad("onetap","Ad 01 · 38 seconds","One tap, <b>a new world</b>",
 "Two friends tap a card, and the phone opens a <b>portal</b> into their next plan.","f-onetap.mp4","p-onetap.jpg",
 [("Audience","Women and friend groups in Riyadh, 25 to 40"),("Goal","App installs, then bookings through short cuts"),("Direction","Four worlds, four looks, so every tap is a reveal"),("Voice","Saudi female voice-over, licensed music, each world's own sound")],
 [("Hook","A question and a glowing phone"),("Adventure","Desert dunes"),("Heritage","Horse riding at sunset"),("Thrill","The highest point")],
 '<div class="note"><em>Cut-downs</em><p>Short retargeting cuts, one activity each (desert, arcade, horse riding, theme park), plus a "ready to book" closer, with two desert hooks to test against each other.</p></div>')
body += ad("variety","Ad 02 · 16 seconds","Riyadh is full of <b>outings</b>",
 "Show <b>how much there is to do</b> in seconds, then ask which one is yours.","f-variety.mp4","p-variety.jpg",
 [("Audience","Cold, sound-on TikTok scrollers in Riyadh"),("Goal","Stop the scroll and drive app downloads"),("Direction","A spinning wall of live tiles that lands on clean activity cards"),("Closing line",'<span dir="rtl" lang="ar">الرياض كلها طلعات… وش تختارين؟</span>')],
 [("Hook","What's the plan today?"),("Cards","Swipe the options"),("Question","Which one is yours?"),("Close","Download theQapp")],
 '<a class="lk2" href="../media/f-variety-dark.mp4" target="_blank" rel="noopener">Watch the dark version ↗</a>', tint=True)
body += ad("friday","Ad 03 · 20 seconds + 10-second offer cut","Friday in <b>Riyadh</b>",
 "The family sofa lifts off like a <b>magic carpet</b> and lands in a fairground.","f-friday.mp4","p-friday.jpg",
 [("Audience","Riyadh families, 25 to 44"),("Goal","App installs, then completed bookings"),("Hook","Friday evening, everyone bored"),("Hero activity","A family day at Six Flags Qiddiya City")],
 [("0 to 3s","The Friday slump"),("The tap","Mum opens theQapp"),("Lift-off","The sofa takes off"),("Payoff","Download now")],
 '<a class="lk2" href="../media/f-friday-conv.mp4" target="_blank" rel="noopener">Watch the offer cut for warm audiences ↗</a>')

def table(head, rows): return '<table class="tb"><tr>'+"".join(f"<th>{h}</th>" for h in head)+"</tr>"+"".join("<tr>"+"".join(f"<td>{c}</td>" for c in r)+"</tr>" for r in rows)+"</table>"
plan = [("Acquisition · 55%","New users in Riyadh. Women-led, 25 to 40. Interests: family, entertainment, events, travel, dining. Broad tested against interests, then <b>1 to 3% lookalikes</b> of installers."),
 ("Retargeting · 25%","People who watched 75%, engaged, visited the profile, installed without registering or left checkout. <b>Purchasers excluded.</b>"),
 ("Testing · 15%","Hooks, order of activities, Download against Book now, women-led against all genders. 5% held in reserve."),
 ("Delivery","Spark Ads from theQapp's own account. For You feed, Pangle off. Maximum Delivery for 7 days, then Cost Cap.")]
pl = "".join(f'<div class="pl"><em>{a}</em><div>{b}</div></div>' for a,b in plan)

page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow"><title>theQapp · Concept case study · Sami Shamaylih</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@200;300;600&family=Inter:wght@400;600&family=JetBrains+Mono:wght@500&display=swap" rel="stylesheet">
<style>{css}</style></head><body>
<nav><div class="w"><a href="../#films">← Sami Shamaylih</a><a class="cv" href="../Sami_Shamaylih_CV.pdf" target="_blank" rel="noopener">CV</a></div></nav>
<header class="yh"><div class="w"><div><span class="lab">Concept ads · TikTok · Riyadh</span><h1>theQapp</h1><p class="tl">Three ways to answer "what's the plan?"</p>
<p class="in">A family and friends activities app. I wrote the concepts, directed the AI production and planned how each ad would be targeted and tested.</p>
<div class="tags"><span>Creative direction</span><span>AI video &amp; voice</span><span>Arabic copy</span><span>TikTok media plan</span></div></div>
<div class="ph"><video src="../media/f-onetap.mp4" poster="../media/p-onetap.jpg" controls playsinline preload="none"></video><small>One tap, a new world</small></div></div></header>
<section><div class="w"><div class="note" style="margin-top:0"><em>Concept ad</em><p>Made for a content creator assignment. Not commissioned or run by theQapp, so there are no live results. Ratings and booking screens in the motion ad are placeholders, offers need checking before use, and budgets and targets are planning figures.</p></div></div></section>
{body}
<section class="mp"><div class="w"><span class="lab">Targeting</span><h2>Who sees it, <b>and when</b></h2><p class="sub">A 28-day Spark Ads plan: cold audiences in, warm viewers back.</p><div class="plg">{pl}</div></div></section>
<section><div class="w"><span class="lab">Budget and measurement</span><h2>A pilot <b>before scale</b></h2>
{table(["Level","28-day media budget","What it is for"],[["Test","SAR 22,500 · $6,000","Android, acquisition only. Prove the hook and cost per install."],["Recommended pilot","SAR 37,500 · $10,000","Adds iOS and retargeting. All three campaigns."],["Scale","SAR 60,000 · $16,000","More test cells once cost per booking holds."]])}
{table(["Target","Acquisition","Retargeting"],[["2-second view rate","30% or more","35% or more"],["CTR","0.8 to 1.2%","1.5 to 2.5%"],["Cost per booking","SAR 120 or less","SAR 50 or less"],["ROAS","1.2x or more","3x or more"]])}
<div class="funnel"><span>Ad</span><i>→</i><span>Install</span><i>→</i><span>Register</span><i>→</i><span>View activity</span><i>→</i><span>Checkout</span><i>→</i><span class="hl">Booking</span></div></div></section>
<section><div class="w"><span class="lab">Look and feel</span><h2>Built from <b>theQapp's colour</b></h2><div class="sws" style="margin-top:36px"><div style="background:#e8364f;color:#fff">Coral<br>brand and buttons</div><div style="background:#ff9a5c">Sunset<br>warmth</div><div style="background:#f7f5ef;border:1px solid var(--line)">Off-white<br>cards</div><div style="background:#14162b;color:#fff">Night<br>type</div></div></div></section>
<section class="end"><div class="w"><span class="lab" style="color:#ffffff80">Next</span><h2>Want ads like these?</h2><div class="b"><a href="../#contact">Get in touch</a><a class="alt" href="../#films">See more work</a></div></div></section>
<script>document.addEventListener('play',e=>document.querySelectorAll('video').forEach(v=>v!==e.target&&v.pause()),true)</script>
</body></html>'''
(H/"theqapp.html").write_text(page)
