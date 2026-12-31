# Builds luminescent-tales.html; run _glass.py after it
import pathlib,re
H=pathlib.Path(__file__).parent
css=(H/'_base.css').read_text()+"""
.fl{display:grid;grid-template-columns:repeat(4,1fr);align-items:start;gap:18px;margin-top:40px}
.fl button{all:unset;box-sizing:border-box;cursor:pointer;display:block;min-width:0}.fl button:focus-visible .fi{outline:3px solid #fff;outline-offset:4px}
.fi{display:block;position:relative;padding:7px;border-radius:26px;background:linear-gradient(135deg,#ffffffa8,#ffffff2b 22%,#ffffff1c 58%,#ffffff7a);border:1px solid #ffffff5c;box-shadow:inset 0 1px 1px #ffffff90,0 18px 40px #0007}
.fi img{display:block;width:100%;height:auto;aspect-ratio:9/16;object-fit:cover;border-radius:20px;background:#06080f}
.fi:after{content:"";position:absolute;right:19px;top:19px;width:44px;height:44px;border-radius:50%;background:#f2efe9 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M9 6.5v11l9-5.5z' fill='%2308090b'/%3E%3C/svg%3E") center/24px no-repeat}
.fl em{display:block;font-style:normal!important;margin-top:16px}.fl b{display:block;font-weight:700;font-size:21px;line-height:1.2;margin-top:4px}.fl small{display:block;font-size:15.5px;line-height:1.45;margin-top:6px}
.lb{position:fixed;inset:0;z-index:100;display:none;place-items:center;background:#000e;padding:20px}.lb.on{display:grid}.lb video{display:block;height:min(86vh,calc(92vw*16/9));aspect-ratio:9/16;border-radius:22px;background:#06080f}
.lbx{position:absolute;top:16px;right:16px;width:48px;height:48px;border-radius:50%;border:0;background:#fff;color:#0c0c0d;font-size:26px;line-height:1;cursor:pointer;z-index:2}
@media(max-width:860px){.fl{grid-template-columns:1fr 1fr;gap:26px 14px}.fl b{font-size:19px}}
"""
F=[('amman','The People Buried Under Amman','1:33','A bulldozer, a road, and faces 9,000 years old.'),
('newyear','The First New Year','1:18','In Babylon, the new year began by making the king cry.'),
('scroll','The Copper Scroll','0:59','A real treasure map that nobody has solved.'),
('man','The Man Nobody Knew','1:05','Australia, 1948. A man with no name and a code in a book.')]
films=''.join(f'<button type="button" data-n="{k}" id="{k}" aria-label="Play {t}"><span class="fi"><img src="../i/lt-{k}.jpg" alt="" loading="lazy" width="720" height="1280"></span><em>{l}</em><b>{t}</b><small>{d}</small></button>' for k,t,l,d in F)
S=[('Find the story','Real places and real mysteries. I check the facts against sources, and theories are told as theories.'),
('Open with the picture','The strangest image comes first, then the title, then the story.'),
('Draw it in light','Every scene is thousands of grains that gather, tell their part, and pour into the next one.'),
('Score every moment','A calm narrator, music and small sounds, timed to the picture so nothing feels random.')]
steps=''.join(f'<div class="st"><i>{i:02d}</i><h3>{a}</h3><p>{b}</p></div>' for i,(a,b) in enumerate(S,1))
page=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow"><title>Luminescent Tales · Animated films · Sami Shamaylih</title>
<style>{css}</style></head><body>
<nav><div class="w"><a href="../#videos">← Sami Shamaylih</a><a class="cv" href="../Sami_Shamaylih_CV.pdf" target="_blank" rel="noopener">CV</a></div></nav>
<header class="yh"><div class="w"><div><span class="lab">Animated film series</span><h1>Luminescent Tales</h1><p class="tl">Stories drawn in light.</p>
<p class="in">My YouTube series of short animated films, made with AI. Some are true stories from history, some are tales with something to say. I choose the stories and direct the look, the voice and the edit.</p>
<div class="tags"><span>Storytelling</span><span>Direction</span><span>AI animation</span><span>Research</span><span>Sound &amp; voice</span></div>
<div style="margin-top:26px"><a class="go" style="display:inline-flex;align-items:center;min-height:50px;padding:0 24px;border-radius:40px;text-decoration:none;font-weight:650" href="https://www.youtube.com/@LuminescentTales" target="_blank" rel="noopener">See the channel ↗</a></div></div>
<div class="ph"><video src="../media/lt-boy.mp4" poster="../i/lt-boy.jpg" controls playsinline preload="none"></video><small>The Boy Made of Light · 1:44 · sound on</small></div></div></header>
<section id="films"><div class="w"><span class="lab">The films</span><h2>True stories, <b>told in light</b></h2><div class="fl">{films}</div></div></section>
<section><div class="w"><span class="lab">How they are made</span><h2>From a fact <b>to a film</b></h2><div class="steps" style="margin-top:40px">{steps}</div></div></section>
<section class="end"><div class="w"><span class="lab">Next</span><h2>Have a story to tell?</h2><div class="b"><a href="../#contact">Get in touch</a><a class="alt" href="../#videos">See more work</a></div></div></section>
<div class="lb" role="dialog" aria-modal="true" aria-label="Film"><button type="button" class="lbx" aria-label="Close">×</button><div></div></div>
<script>
const lb=document.querySelector('.lb'),box=lb.lastElementChild;let op;
const shut=()=>{{if(!lb.classList.contains('on'))return;box.innerHTML='';lb.classList.remove('on');document.body.style.overflow='';op&&op.focus()}};
document.querySelector('.fl').addEventListener('click',e=>{{const b=e.target.closest('button');if(!b)return;op=b;const n=b.dataset.n,v=document.createElement('video');v.src=`../media/lt-${{n}}.mp4`;v.poster=`../i/lt-${{n}}.jpg`;v.controls=v.playsInline=v.autoplay=true;box.innerHTML='';box.append(v);lb.classList.add('on');document.body.style.overflow='hidden';lb.querySelector('.lbx').focus();v.play().catch(()=>{{}})}});
lb.addEventListener('click',e=>{{if(e.target===lb||e.target.closest('.lbx'))shut()}});addEventListener('keydown',e=>e.key==='Escape'&&shut());
document.addEventListener('play',e=>document.querySelectorAll('video').forEach(v=>v!==e.target&&v.pause()),true)</script>
</body></html>'''
(H/'luminescent-tales.html').write_text(page)
