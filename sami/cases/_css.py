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
