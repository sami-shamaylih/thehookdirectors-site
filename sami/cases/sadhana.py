# builds cases/sadhana.html (same look as the other case studies)
import pathlib, re
H = pathlib.Path(__file__).parent
css = "".join(re.findall(r"<style>(.*?)</style>", (H/"yallatte.html").read_text(), re.S))
APP = "https://quiet-lamp-wine.vercel.app/"
css += """
:root{--pi:#14162b;--ch:#8a5a24;--cd:#f6f2ec}
.yh{background:radial-gradient(70% 90% at 78% 45%,#4b3f72,transparent 70%),#14162b}
.yh h1{color:#ffe2b8;font-weight:300}.yh .lab,.yh .tl,.yh p.in{color:#f6f2ec}.yh .lab{color:#ffcf8a}.yh .tags span{border-color:#ffffff40;color:#f6f2ec}
.go{display:inline-block;margin-top:28px;background:#ffcf8a;color:#14162b;text-decoration:none;font-weight:600;padding:14px 24px;border-radius:999px}
.fl{display:grid;grid-template-columns:repeat(4,1fr);gap:26px 16px;margin-top:42px}
.fl{align-items:start}.fl button{all:unset;cursor:pointer;display:block}.fl button:focus-visible .fi{outline:3px solid #ffcf8a;outline-offset:3px}
.fi{display:block;position:relative;border-radius:18px;overflow:hidden;background:#14162b}.fi img{display:block;width:100%;height:auto;aspect-ratio:9/16;object-fit:cover;transition:transform .6s}.fl button:hover img{transform:scale(1.03)}
.fi:after{content:"";position:absolute;right:12px;top:12px;width:40px;height:40px;border-radius:50%;background:#fff url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 40 40'%3E%3Cpath d='M16 13l12 7-12 7z' fill='%2314162b'/%3E%3C/svg%3E")}
.fi u{position:absolute;left:12px;top:19px;text-decoration:none;font:500 11px var(--M);color:#fff;background:#000a;border-radius:999px;padding:5px 10px}
.fl em{display:block;font:500 11px var(--M);font-style:normal;color:var(--ch);text-transform:uppercase;margin-top:12px}.fl b{display:block;font:600 19px/1.25 var(--D);letter-spacing:-.02em}.fl small{display:block;color:var(--soft);font-size:14px;line-height:1.45;margin-top:3px}
.day{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-top:42px}.day figure{margin:0}.day img{display:block;width:100%;aspect-ratio:390/844;object-fit:cover;object-position:top;border-radius:26px;border:6px solid var(--ink);background:var(--ink)}
.day em{display:inline-grid;place-items:center;width:30px;height:30px;border-radius:50%;background:var(--ink);color:#ffcf8a;font:500 13px var(--M);font-style:normal;margin-top:16px}.day b{display:block;font:600 21px var(--D);letter-spacing:-.02em;margin-top:8px}.day p{color:#3a3a3e;font-size:15px;line-height:1.5}
.pl em{color:#ffcf8a}
.vo{display:grid;grid-template-columns:repeat(2,minmax(0,250px)) 1fr;gap:clamp(18px,4vw,48px);align-items:center}.vo img{display:block;width:100%;border-radius:26px;border:6px solid var(--ink);background:var(--ink)}
.ac{display:grid;grid-template-columns:1.2fr .8fr;gap:clamp(28px,5vw,72px);align-items:center}.ac ol{margin:24px 0 0;padding:0;list-style:none}.ac li{padding:14px 0;border-top:1px solid var(--line)}.ac li b{font-weight:600}
.ac .go{background:var(--ink);color:#fff}.qr{background:#fff;border:1px solid var(--line);border-radius:26px;padding:26px;text-align:center;max-width:300px;margin:0 auto}.qr img{width:100%;display:block}.qr small{display:block;font:500 12px var(--M);color:var(--soft);margin-top:14px}
.lb{position:fixed;inset:0;z-index:100;display:none;place-items:center;background:#000d;padding:20px}.lb.on{display:grid}.lb video{display:block;max-height:86vh;max-width:92vw;aspect-ratio:9/16;border-radius:22px;background:#06080f}
.lbx{position:absolute;top:16px;right:16px;width:44px;height:44px;border-radius:50%;border:0;background:#fff;color:#0c0c0d;font-size:24px;line-height:1;cursor:pointer}
@media(max-width:560px){.fi:after{width:32px;height:32px;right:9px;top:9px}.fi u{left:9px;top:14px;font-size:9.5px;padding:3px 7px}}
@media(max-width:860px){.fl,.day{grid-template-columns:repeat(2,1fr)}.vo{grid-template-columns:1fr 1fr}.vo>div{grid-column:1/-1;grid-row:1}.ac{grid-template-columns:1fr}}
"""
F = [("Arrive","A keeper, a lamp and the wind"),("The loop","A stranger asks for one spoon of oil"),("The promise","The storm comes back, and the bowl is empty"),
 ("The wave","A fisherman turns to face the big one"),("The first gate","An old city, guarded from the wrong end"),("The room at 2 a.m.","One blue light still on, third floor"),
 ("The sap","How a tree carries its strength up to flower"),("Pull over","A tired driver and signs that get louder"),("The weight","A boxer finds out what he is carrying"),
 ("The ground holds","Ten small drops, and a light that travels"),("The merchant","A salesman whose voice sounds like yours"),("The gap","An archer finds the space before the arrow")]
films = "".join(f'<button type="button" data-n="{i}" aria-label="Play day {i}, {t}"><span class="fi"><img src="img/lamp-{i}.jpg" alt="" loading="lazy" width="480" height="853">{"<u>With narrator</u>" if i==7 else ""}</span><em>Day {i}</em><b>{t}</b><small>{d}</small></button>' for i,(t,d) in enumerate(F,1))
D = [("lamp-12","Watch","A 74-second story opens the day."),("lamp-s-home","Press","The film fades into this same circle. You press it yourself, and breathe."),
 ("lamp-s-mark","Write","One practice, one honest line. It stays on your phone."),("lamp-s-lamp","Light it","One more lamp out of forty.")]
day = "".join(f'<figure><img src="img/{a}.jpg" alt="{b} screen" loading="lazy"><em>{i}</em><b>{b}</b><p>{c}</p></figure>' for i,(a,b,c) in enumerate(D,1))
P = [("The ending is the start","Every film ends on the app's own home circle, so watching turns into doing."),
 ("Strict, and kind","The forty days are unbroken. Slip, and you go back to day one, with no shame in the words."),
 ("Each world sounds like itself","Rain, an oud in the night market, a truck engine, leaves. The sea is only heard where there is a sea."),
 ("Private by design","No account and no sign-up. What you write stays on your own device, and real helplines are one tap away.")]
pl = "".join(f'<div class="pl"><em>{a}</em><div>{b}</div></div>' for a,b in P)

page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow"><title>Sadhana · App and film series · Sami Shamaylih</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@200;300;600&family=Inter:wght@400;600&family=JetBrains+Mono:wght@500&display=swap" rel="stylesheet">
<style>{css}</style></head><body>
<nav><div class="w"><a href="../#films">← Sami Shamaylih</a><a class="cv" href="../Sami_Shamaylih_CV.pdf" target="_blank" rel="noopener">CV</a></div></nav>
<header class="yh"><div class="w"><div><span class="lab">App + animated film series · in progress</span><h1>Sadhana</h1><p class="tl">Forty days. Forty short films.</p>
<p class="in">An app that helps men quit porn and put that energy somewhere better, one story and one breath a day. I came up with it, shaped the 40-day journey, and directed the design, films and sound, building it all with AI.</p>
<div class="tags"><span>Concept</span><span>Storytelling</span><span>Animation</span><span>App design</span><span>Sound &amp; voice</span></div>
<a class="go" href="{APP}" target="_blank" rel="noopener">Open the app ↗</a></div>
<div class="ph"><video src="../media/f-lamp-12.mp4" poster="img/lamp-12.jpg" controls playsinline preload="none"></video><small>Day 12, The gap · tap for sound</small></div></div></header>
<section id="films"><div class="w"><span class="lab">The films</span><h2>Twelve worlds, <b>one light</b></h2><p style="margin-top:16px;max-width:56ch;color:#3a3a3e">Each film is a small parable, and each one ends back at the light. The first twelve are finished. The other twenty-eight are written and still to be animated.</p>
<div class="fl">{films}</div></div></section>
<section style="background:var(--tint)"><div class="w"><span class="lab">Inside the app</span><h2>One day, <b>about ten minutes</b></h2><div class="day">{day}</div></div></section>
<section><div class="w vo"><img src="img/lamp-s-heavy.jpg" alt="Voice practice screen: It has always been yours" loading="lazy"><img src="img/lamp-s-sit.jpg" alt="Sit for a while: list of guided practices" loading="lazy"><div><span class="lab">For the hard moments</span><h2>A voice that <b>stays with you</b></h2><p style="margin-top:18px;color:#3a3a3e">When it gets heavy, one tap starts a seven-minute guided practice. It slows you down, moves your attention, then asks you to picture an ordinary morning one year from now.</p></div></div></section>
<section class="mp"><div class="w"><span class="lab">The thinking</span><h2>Choices that <b>shaped it</b></h2><div class="plg">{pl}</div></div></section>
<section><div class="w"><span class="lab">Look and feel</span><h2>Night, <b>and a small light</b></h2><div class="sws" style="margin-top:36px"><div style="background:#14162b;color:#fff">Night<br>where stories begin</div><div style="background:#4b3f72;color:#fff">Dusk<br>depth</div><div style="background:#ffcf8a;color:#14162b">Lamplight<br>the one warm thing</div><div style="background:#f4f6fb;color:#14162b;border:1px solid var(--line)">Pearl<br>where you land</div></div></div></section>
<section id="try"><div class="w ac"><div><span class="lab">Try it</span><h2>Open it <b>on your phone</b></h2>
<ol><li><b>Open the link</b>, or scan the code. There is nothing to install and no sign-up.</li><li><b>Tap Day 1</b> and watch the first film, with sound on.</li><li><b>Keep it as an app.</b> iPhone: Share, then Add to Home Screen. Android: browser menu, then Add to Home screen.</li></ol>
<a class="go" href="{APP}" target="_blank" rel="noopener">Open the app ↗</a><p style="margin-top:18px;font-size:14px;color:var(--soft)">For adults, 18 and over. Sadhana is a working title. The app is a companion, not treatment.</p></div>
<a class="qr" href="{APP}" target="_blank" rel="noopener" style="text-decoration:none"><img src="img/lamp-qr.svg" alt="QR code that opens the app"><small>Scan to open</small></a></div></section>
<section class="end"><div class="w"><span class="lab" style="color:#ffffff80">Next</span><h2>Have a story to build?</h2><div class="b"><a href="../#contact">Get in touch</a><a class="alt" href="../#films">See more work</a></div></div></section>
<div class="lb" role="dialog" aria-modal="true" aria-label="Film"><button type="button" class="lbx" aria-label="Close">×</button><div></div></div>
<script>
const lb=document.querySelector('.lb'),box=lb.lastElementChild;let op;
const shut=()=>{{if(!lb.classList.contains('on'))return;box.innerHTML='';lb.classList.remove('on');document.body.style.overflow='';op&&op.focus()}};
document.querySelector('.fl').addEventListener('click',e=>{{const b=e.target.closest('button');if(!b)return;op=b;const n=b.dataset.n,v=document.createElement('video');v.src=`../media/f-lamp-${{n}}.mp4`;v.poster=`img/lamp-${{n}}.jpg`;v.controls=v.playsInline=v.autoplay=true;box.innerHTML='';box.append(v);lb.classList.add('on');document.body.style.overflow='hidden';lb.querySelector('.lbx').focus();v.play().catch(()=>{{}})}});
lb.addEventListener('click',e=>{{if(e.target===lb||e.target.closest('.lbx'))shut()}});addEventListener('keydown',e=>e.key==='Escape'&&shut());
document.addEventListener('play',e=>document.querySelectorAll('video').forEach(v=>v!==e.target&&v.pause()),true)</script>
</body></html>'''
(H/"sadhana.html").write_text(page)
