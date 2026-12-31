# Builds how-i-deliver.html; run _glass.py after it. Every number comes from the arabian-odyssey, martech-saudi and cairo-amman-bank case studies.
import pathlib
H=pathlib.Path(__file__).parent
css=(H/'_base.css').read_text()+"""
.rl{list-style:none;margin:44px 0 0;padding:0;position:relative}.rl:before{content:"";position:absolute;left:21px;top:22px;bottom:40px;width:2px;background:linear-gradient(#f2efe9,#ffffff30)}
.rl li{position:relative;display:grid;grid-template-columns:44px minmax(0,.8fr) minmax(0,1.6fr);gap:6px 26px;padding:0 0 38px;align-items:start}.rl i{width:44px;height:44px;border-radius:50%;display:grid;place-items:center;background:#f2efe9;color:#08090b;font:750 16px Arch;font-style:normal;position:relative}
.rl b{font-size:clamp(23px,2.4vw,32px);font-weight:700;line-height:1.15;padding-top:6px}.rl p{color:#dedad4;padding-top:9px;max-width:56ch}.rl small{display:inline-block;font-size:15px;margin-top:10px;padding:6px 14px;border-radius:30px;border:1px solid #ffffff3a;color:#f2efe9}
.ck{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:40px}.ck div,.rp{background:linear-gradient(135deg,#ffffff26,#ffffff0b 42%,#ffffff07 62%,#ffffff1a);border:1px solid #ffffff30;box-shadow:inset 0 1px 0 #ffffff55;border-radius:24px}
.ck div{display:grid;grid-template-columns:30px 1fr;gap:4px 16px;padding:22px 24px}.ck div:before{content:"";grid-row:1/3;width:28px;height:28px;border-radius:50%;background:#f2efe9 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M6.5 12.5l3.6 3.6 7.4-8' fill='none' stroke='%2308090b' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/22px no-repeat}
.ck b{font-size:19px;font-weight:700;line-height:1.35}.ck span{color:#dedad4;font-size:16px;line-height:1.5}
.rp{margin-top:40px;padding:clamp(22px,3.4vw,44px)}.rp header{display:flex;justify-content:space-between;gap:12px 30px;flex-wrap:wrap;padding:0 0 22px;border-bottom:1px solid #ffffff2b;font-size:16px;color:#dedad4}.rp header b{font-size:21px;font-weight:700}
.rk{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;padding:28px 0}.rk b{display:block;font:900 clamp(44px,5.6vw,82px)/.9 Arch;font-stretch:62%}.rk span{display:block;color:#dedad4;font-size:16px;margin-top:8px}
.rn{display:grid;grid-template-columns:repeat(3,1fr);gap:22px 30px;border-top:1px solid #ffffff2b;padding-top:24px}.rn b{display:block;font-size:17px;font-weight:700;margin-bottom:6px}.rn p{color:#dedad4;font-size:16px;line-height:1.5}
@media(max-width:860px){.rl li{grid-template-columns:44px 1fr;gap:0 18px;padding-bottom:30px}.rl p{grid-column:2}.ck,.rn{grid-template-columns:1fr}.rk{grid-template-columns:1fr 1fr}}
"""
R=[('Brief','One goal, one audience, one number to hit. Agreed in writing, so nobody argues about it later.','At the bank, every goal got its own campaign'),
('Plan','Who does what and by when: creative, page, tracking, approvals and budget.','One owner and one date per task'),
('Make and approve','I brief the agency, designers or creators, collect feedback in one place and send back one clear list.','At the bank, I directed the external agency'),
('Launch and watch','Everything is checked before it goes live. Then I read the numbers and move budget to what works.','If it is off, you hear it from me first'),
('Report','What we did, what it cost, what worked, and what to do next time.','Presented to management and clients')]
rl=''.join(f'<li><i>{i}</i><b>{a}</b><p>{b}<br><small>{c}</small></p></li>' for i,(a,b,c) in enumerate(R,1))
C=[('Goal and audience','Match the brief, word for word.'),('Creative','Right sizes, right language, spelling read twice, final version approved.'),('Page and links','Every link opened on a phone. One page, one action.'),
('Tracking','Pixel and events fire, and a test lead arrives where it should.'),('Budget and dates','Daily limit, start and end set, and seen by a second person.'),('Rules and people','Platform ad policies checked, participants informed, and one contact on call.')]
ck=''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a,b in C)
page=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow"><title>How I deliver · Campaign delivery · Sami Shamaylih</title>
<style>{css}</style></head><body>
<nav><div class="w"><a href="../#how">← Sami Shamaylih</a><a class="cv" href="../Sami_Shamaylih_CV.pdf" target="_blank" rel="noopener">CV</a></div></nav>
<header class="yh dl"><div class="w"><div><span class="lab">Campaign delivery</span><h1>How I deliver</h1><p class="tl">From the first brief to the final report.</p>
<p class="in">A good idea still needs a plan, people, dates and someone who follows up. This is how I run a campaign, with real examples from my work.</p>
<div class="tags"><span>Planning</span><span>Clients</span><span>Agencies and creators</span><span>Quality checks</span><span>Reporting</span></div></div></div></header>
<section><div class="w"><h2>Five steps, <b>one owner</b></h2><ol class="rl">{rl}</ol></div></section>
<section><div class="w"><span class="lab">Before anything goes live</span><h2>The launch <b>check</b></h2><div class="ck">{ck}</div></div></section>
<section><div class="w two"><div><span class="lab">When it goes wrong</span><h2>Stop, fix, <b>go again</b></h2></div><div class="body"><p class="big" style="font-size:clamp(24px,3vw,40px)!important">2,193 visits. No calls.</p><p>That was the first test of MarTech Agency’s campaign in Saudi Arabia. The ads worked and the page didn’t, so I recommended pausing the spend instead of paying for more clicks.</p><p>We rebuilt the page for Saudi brands with an easier first step. The campaign went on to bring <b>3 meetings</b>.</p><p><a href="martech-saudi.html">Read the case study</a></p></div></div></section>
<section><div class="w"><span class="lab">The final report</span><h2>One page, <b>no fog</b></h2>
<div class="rp"><header><b>Arabian Odyssey, participant campaign</b><span>Amman · Meta ads to WhatsApp</span></header>
<div class="rk"><div><b>162</b><span>leads</span></div><div><b>140</b><span>sign-ups</span></div><div><b>$25.77</b><span>ad spend</span></div><div><b>6</b><span>days of ads</span></div></div>
<div class="rn"><div><b>What we did</b><p>A curiosity ad led to a WhatsApp chat, a short screening, then a pick for each shoot.</p></div><div><b>What worked</b><p>Asking “What is this?” instead of explaining it. 160 chats started, at $0.16 each.</p></div><div><b>What comes next</b><p>Only a handful were needed per shoot, so the rest became the pool for future episodes.</p></div></div></div>
<p style="margin-top:22px"><a href="arabian-odyssey.html">Read the case study</a></p></div></section>
<section class="end"><div class="w"><span class="lab">Next</span><h2>Have a campaign to run?</h2><div class="b"><a href="../#contact">Get in touch</a><a class="alt" href="../#work">See my work</a></div></div></section>
</body></html>'''
(H/'how-i-deliver.html').write_text(page)
