import html, pathlib
H = pathlib.Path(__file__).parent

CSS = """
:root{--ink:#0c0c0d;--soft:#6b6b70;--line:#e7e7e4;--tint:#f5f5f2;--acc:#c6f432;--D:"Inter Tight",Inter,system-ui,sans-serif;--M:"JetBrains Mono",ui-monospace,monospace}
*{box-sizing:border-box;margin:0;padding:0;min-width:0}
body{background:#fff;color:var(--ink);font:17px/1.65 Inter,system-ui,sans-serif;-webkit-font-smoothing:antialiased}
a{color:inherit}
.w{max-width:1120px;margin:0 auto;padding:0 max(5vw,18px)}
h1,h2,h3{font-family:var(--D);letter-spacing:-.035em;line-height:1.02}
.lab{font:500 12px var(--M);color:var(--soft);letter-spacing:.04em;text-transform:uppercase;display:block;margin-bottom:14px}
mark{background:linear-gradient(transparent 58%,var(--acc) 58%);color:inherit;padding:0 .06em}
nav{position:sticky;top:0;z-index:5;background:#ffffffe6;backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
nav .w{display:flex;justify-content:space-between;align-items:center;height:62px}
nav a{text-decoration:none;font-weight:600;font-size:15px}
nav .cv{background:var(--ink);color:#fff;padding:9px 16px;border-radius:999px;font-size:14px}
.hero{padding:clamp(48px,8vw,104px) 0 clamp(36px,5vw,64px);display:grid;grid-template-columns:1.15fr .85fr;gap:clamp(28px,5vw,72px);align-items:center}
.hero h1{font-size:clamp(46px,7.4vw,104px);font-weight:200}.hero h1 b{font-weight:600}
.hero p{font-size:clamp(18px,1.6vw,21px);color:#3a3a3e;margin-top:22px;max-width:34ch}
.tags{display:flex;flex-wrap:wrap;gap:8px;margin-top:26px}
.tags span{font:500 12px var(--M);border:1px solid var(--line);padding:7px 12px;border-radius:999px}
.hero img{width:100%;border-radius:26px;display:block;box-shadow:0 30px 60px -30px #0006}
.nums{background:var(--ink);color:#fff}
.nums .w{display:grid;grid-template-columns:repeat(4,1fr)}
.nums div{padding:clamp(28px,4vw,48px) 20px;border-left:1px solid #ffffff1f}.nums div:first-child{border-left:0;padding-left:0}
.nums b{display:block;font:300 clamp(38px,5vw,64px)/1 var(--D);letter-spacing:-.04em;color:var(--acc)}
.nums small{display:block;margin-top:10px;color:#ffffffb3;font-size:14px}
sec,section{display:block;padding:clamp(56px,8vw,112px) 0;border-bottom:1px solid var(--line)}
.two{display:grid;grid-template-columns:.8fr 1.2fr;gap:clamp(24px,5vw,80px)}
h2{font-size:clamp(32px,4.2vw,54px);font-weight:300}h2 b{font-weight:600}
.body p+p{margin-top:16px}.body p{color:#2e2e32}
.facts{display:grid;grid-template-columns:repeat(2,1fr);gap:1px;background:var(--line);border:1px solid var(--line);border-radius:20px;overflow:hidden;margin-top:28px}
.facts div{background:#fff;padding:20px 22px}.facts em{display:block;font:500 11px var(--M);color:var(--soft);font-style:normal;text-transform:uppercase;letter-spacing:.05em}.facts strong{display:block;margin-top:6px;font-weight:600;font-size:16px;line-height:1.4}
.steps{display:grid;grid-template-columns:repeat(2,1fr);gap:16px;margin-top:40px}
.st{background:var(--tint);border-radius:22px;padding:28px}
.st i{font:500 13px var(--M);font-style:normal;display:inline-grid;place-items:center;width:34px;height:34px;border-radius:50%;background:var(--ink);color:var(--acc)}
.st h3{font-size:24px;font-weight:600;margin:18px 0 8px}.st p{color:#3a3a3e;font-size:16px}
.gal{display:grid;grid-template-columns:repeat(var(--n,3),1fr);gap:16px;margin-top:40px}
.gal figure{margin:0}.gal img{width:100%;display:block;border-radius:18px;border:1px solid var(--line)}
.gal figcaption{font:500 12px var(--M);color:var(--soft);margin-top:10px}
.funnel{display:flex;gap:10px;flex-wrap:wrap;margin-top:34px;align-items:center}
.funnel span{background:#fff;border:1px solid var(--line);border-radius:14px;padding:14px 18px;font-weight:600}
.funnel i{font-style:normal;color:var(--soft)}
.funnel span.hl{background:var(--acc);border-color:var(--acc)}
.end{background:var(--ink);color:#fff;text-align:center;border:0}
.end h2{font-size:clamp(34px,5vw,64px)}
.end .b{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin-top:30px}
.end a{text-decoration:none;font-weight:600;padding:13px 22px;border-radius:999px;background:var(--acc);color:var(--ink)}
.end a.alt{background:transparent;color:#fff;border:1px solid #ffffff40}
.mp{background:var(--ink);color:#fff;border:0}.mp .lab{color:#ffffff80}.plg{display:grid;grid-template-columns:repeat(2,1fr);gap:1px;background:#ffffff1f;border-radius:22px;overflow:hidden;margin-top:40px}.pl{background:#151517;padding:28px}.pl em{display:block;font:500 12px var(--M);font-style:normal;color:var(--acc);text-transform:uppercase;letter-spacing:.05em;margin-bottom:12px}.pl div{color:#ffffffd9;font-size:16px}.pl b{color:#fff}.pl ul{margin:8px 0 0 18px}.pl li{margin:4px 0}@media(max-width:860px){.plg{grid-template-columns:1fr}}
ul.sk{list-style:none;margin-top:8px}ul.sk li{padding:14px 0;border-top:1px solid var(--line);display:flex;gap:14px}ul.sk li:before{content:"";flex:none;width:10px;height:10px;border-radius:50%;background:var(--acc);margin-top:9px;box-shadow:0 0 0 3px #0c0c0d}
@media(max-width:860px){.hero,.two{grid-template-columns:1fr}.nums .w{grid-template-columns:repeat(2,1fr)}.nums div:nth-child(3){border-left:0;padding-left:0}.nums div{border-top:1px solid #ffffff1f}.steps{grid-template-columns:1fr}.gal{grid-template-columns:repeat(2,1fr)}}
@media(max-width:520px){.gal{grid-template-columns:1fr}.facts{grid-template-columns:1fr}}
"""

def page(slug, title, kicker, h1, lede, tags, hero, nums, brief, facts, challenge, steps, gal, galn, funnel, proof_title, proof_text, proof, shows, plan):
    e = html.escape
    nm = "".join(f"<div><b>{a}</b><small>{e(b)}</small></div>" for a, b in nums)
    fc = "".join(f"<div><em>{e(a)}</em><strong>{e(b)}</strong></div>" for a, b in facts)
    sp = "".join(f'<div class="st"><i>0{i+1}</i><h3>{e(a)}</h3><p>{e(b)}</p></div>' for i, (a, b) in enumerate(steps))
    gl = "".join(f'<figure><img src="img/{a}" alt="{e(b)}" loading="lazy"><figcaption>{e(b)}</figcaption></figure>' for a, b in gal)
    fn = '<i>→</i>'.join(f'<span class="{ "hl" if i==len(funnel)-1 else ""}">{e(x)}</span>' for i, x in enumerate(funnel))
    pf = "".join(f'<figure><img src="img/{a}" alt="{e(b)}" loading="lazy"><figcaption>{e(b)}</figcaption></figure>' for a, b in proof)
    sk = "".join(f"<li>{e(x)}</li>" for x in shows)
    pl = "".join(f'<div class="pl"><em>{e(a)}</em><div>{b}</div></div>' for a, b in plan)
    tg = "".join(f"<span>{e(x)}</span>" for x in tags)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow"><title>{e(title)} · Case study · Sami Shamaylih</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@200;300;600&family=Inter:wght@400;600&family=JetBrains+Mono:wght@500&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<nav><div class="w"><a href="../#work">← Sami Shamaylih</a><a class="cv" href="../Sami_Shamaylih_CV.pdf" target="_blank" rel="noopener">CV</a></div></nav>
<header class="w hero"><div><span class="lab">Case study · {e(kicker)}</span><h1>{h1}</h1><p>{e(lede)}</p><div class="tags">{tg}</div></div><img src="img/{hero}" alt="{e(title)} ad"></header>
<div class="nums"><div class="w">{nm}</div></div>
<section><div class="w two"><div><span class="lab">The brief</span><h2>What it <b>had to do</b></h2></div><div class="body">{brief}<div class="facts">{fc}</div></div></div></section>
<section><div class="w two"><div><span class="lab">The challenge</span><h2>The <b>hard part</b></h2></div><div class="body">{challenge}</div></div></section>
<section style="background:var(--tint)"><div class="w"><span class="lab">The approach</span><h2>How I <b>ran it</b></h2><div class="steps" style="--x:0">{sp.replace('class="st"','class="st" style="background:#fff"')}</div><div class="funnel">{fn}</div></div></section>
<section class="mp"><div class="w"><span class="lab">The media plan</span><h2>The <b>planning</b> behind it</h2><div class="plg">{pl}</div></div></section>
<section><div class="w"><span class="lab">The creative</span><h2>The <b>ads</b></h2><div class="gal" style="--n:{galn}">{gl}</div></div></section>
<section><div class="w"><span class="lab">The results</span><h2>{proof_title}</h2><div class="body" style="max-width:62ch;margin-top:20px">{proof_text}</div>{('<div class="gal" style="--n:2">'+pf+'</div>') if proof else ''}</div></section>
<section><div class="w two"><div><span class="lab">What it shows</span><h2>Why it <b>matters</b> for your brand</h2></div><ul class="sk">{sk}</ul></div></section>
<section class="end"><div class="w"><span class="lab" style="color:#ffffff80">Next</span><h2>Want results like this?</h2><div class="b"><a href="../#contact">Get in touch</a><a class="alt" href="../#work">See more work</a></div></div></section>
</body></html>"""

wr = page("wadi-rum", "Wadi Rum Film Camp", "Campaign & creative",
  "Wadi Rum <b>Film Camp</b>",
  "Filling a four-day cinematography camp in the middle of the desert, with one set of ads and one clear promise.",
  ["Campaign strategy", "Ad creative", "Meta paid social", "Sign-up funnel"],
  "wr-1.jpg",
  [("200K+", "ad views"), ("500+", "link clicks"), ("40", "sign-ups"), ("~8%", "of clickers signed up")],
  "<p>An advanced, hands-on cinematography camp in Wadi Rum. In four days, participants plan, shoot and edit <mark>two short films of about ten minutes each</mark>, working as crews under trainers.</p><p>My job was to fill it: the campaign strategy, the ad creative and the paid social that sent people to sign up.</p>",
  [("Format", "4 days · online prep + 3 days in Wadi Rum"), ("Output", "Two ~10-minute short films"), ("On location", "Golden-hour and sunrise shoots, campfire reviews"), ("Post", "Editing in DaVinci Resolve / Premiere, rough-cut screening")],
  "<p>This is a paid, multi-day trip to the desert. People need to <mark>picture themselves on a real film set</mark>, and trust that they'll leave with real work, not a sightseeing tour with a camera.</p><p>The ads had one shot in the feed to make that case, so they had to sell the experience in a single frame.</p>",
  [("Sell the set, not the sand", "Every visual puts the viewer on a working film set: cinema cameras, lights, crews and a director, with Wadi Rum as the backdrop rather than the subject."),
   ("One promise, one action", "The same message on every ad: Advanced program. Learn. Shoot. Create. One call to action: Sign up now."),
   ("Three scenes, one lockup", "Three variations ran under the same title lockup, so the camp stayed instantly recognisable while the scene changed."),
   ("Straight to sign-up", "Paid social on Facebook and Instagram sent people from the ad straight to the sign-up, with nothing in between.")],
  [("wr-1.jpg", "Crew on set"), ("wr-2.jpg", "Trainer with participants"), ("wr-3.jpg", "Tracking shot from the truck")], 3,
  ["Ad in the feed", "Link click", "Sign-up form", "Seat booked"],
  "40 people <b>signed up</b>",
  "<p>The campaign reached <mark>200K+ views</mark> and drove <mark>500+ link clicks</mark>, which turned into <mark>40 sign-ups</mark> for a paid desert programme. That's roughly <b>1 in 12</b> people who clicked going on to sign up.</p>",
  [],
  ["I can sell a high-commitment, paid experience, not just a cheap click.", "One clear promise beats a list of features, especially in a single frame.", "I make the creative and run the media, so the message stays the same from ad to sign-up."],
  [("Audience segments", "<ul><li><b>Film &amp; media students</b> and recent graduates</li><li><b>Creators &amp; freelance videographers</b> who want to level up</li><li><b>Outdoor &amp; travel lovers</b> drawn to Wadi Rum</li></ul>Jordan-wide, weighted to Amman, where the bus leaves from."),
 ("Creative A/B test", "Three visuals, <b>same copy, same lockup</b>. Only the scene changed, so the test showed which picture made people click, not which words."),
 ("Budget split", "A short test phase with spend spread evenly across all three ads, then the budget moved to the <b>ads with the cheapest link clicks</b>."),
 ("Optimisation", "Optimised for link clicks to the sign-up, then <b>retargeted people who clicked but didn't sign up</b> with a reminder before seats closed.")])

sp = page("sound-portrait", "Sound Portrait", "Gift brand I launched",
  "Sound <b>Portrait</b>",
  "A gift brand I built from scratch: a personal song made from your story, framed with your photo. Scan the frame to play it.",
  ["Brand", "Product", "Ad creative", "Facebook & Instagram ads"],
  "sp-ad.jpg",
  [("720K+", "views on Facebook & Instagram"), ("2.1K", "link clicks"), ("140K+", "people reached on Instagram"), ("Paid", "orders")],
  "<p>Sound Portrait turns someone's story into an original song, then prints it as a framed photo with a QR code. Scan it and the song plays. <mark>Made for birthdays and anniversaries.</mark></p><p>I built the whole thing: the brand, the product flow and the ads, and I ran the paid campaigns on Facebook and Instagram.</p>",
  [("Product", "Personal song + framed photo with a QR player"), ("Occasions", "Birthdays, anniversaries, gifts"), ("Channels", "Facebook & Instagram ads"), ("Goal", "Paid orders")],
  "<p>Nobody is searching for \"a framed song\". It's a new kind of gift, so the ad had to <mark>explain the product and make you feel something</mark> in the same second.</p><p>And it had to work as a real business behind the ad: song, player page, QR, print and delivery.</p>",
  [("Sell the moment", "The ad shows the gift being opened: the reaction, the frame and the phone playing \"Our Song\". The product explains itself through the moment."),
   ("Say it in six words", "\"Your story. Your song.\" with one line of how it works: a personal song, framed with your photo, scan to play."),
   ("Build the system behind it", "I wrote the product spec: each song gets its own player page and QR code, then goes to print-on-demand partners for framing and delivery."),
   ("Go beyond ads", "I wrote a collaboration proposal for gift shops, so the product could sell in stores as well as online.")],
  [("sp-ad.jpg", "Main ad · Your story. Your song.")], 1,
  ["Ad in the feed", "Link click", "Song brief", "Paid order"],
  "Real views, real <b>orders</b>",
  "<p>The campaigns ran in autumn 2025. On Facebook they reached <mark>526.6K views and 1.7K link clicks</mark>. On Instagram they added <mark>195.1K views, 140.6K accounts reached and 453 link clicks</mark>, plus 1.1K new followers. Together that's <b>720K+ views and 2.1K link clicks</b>, which turned into paid orders.</p><p>Here are the screenshots straight from Meta:</p>",
  [("sp-fb.jpg", "Facebook insights · 2025"), ("sp-ig.jpg", "Instagram insights · 2025")],
  ["I can launch a brand from zero: product, positioning, creative and media.", "I make new ideas easy to understand in one frame.", "I report with real platform numbers, not guesses."],
  [("Audience segments", "<ul><li><b>Partners with an anniversary coming up</b></li><li><b>Friends &amp; family of people with a birthday soon</b></li><li><b>Gift buyers</b> interested in personalised and handmade gifts</li></ul>"),
 ("Creative A/B test", "Tested the <b>angle</b>: the emotional reaction (opening the gift) against the product itself (frame + QR). The reaction angle led, so it became the main ad."),
 ("Budget split", "Small test budgets per angle and audience first, then <b>scaled the winning pair</b>, with spend pushed harder in the weeks before gifting moments."),
 ("Optimisation", "Optimised for link clicks to the order page, and <b>retargeted visitors</b> who looked but didn't order, with the \"scan to play\" message.")])

(H / "wadi-rum.html").write_text(wr)
(H / "sound-portrait.html").write_text(sp)
print("ok")
