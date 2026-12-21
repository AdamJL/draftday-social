# Split-panel and icon layouts (1080x1350), as an alternative to build.py's centered text cards.
# Run from tools/: python3 build_split.py [NAME_PREFIX ...]. Edit L to add posts.
import asyncio, sys
from playwright.async_api import async_playwright
src = open('build.py').read(); exec(src[:src.index('css="""')])  # logos C, R, W
css = """*{margin:0;box-sizing:border-box}
body{width:1080px;height:1350px;font-family:Poppins;position:relative;overflow:hidden;background:#0E1420;color:#fff}
.p{position:absolute;left:0;right:0;padding:0 84px}
.ink{background:#0E1420;color:#fff}.white{background:#fff;color:#0E1420}.blue{background:#4F82EE;color:#fff}
.logo{height:56px;display:block}
h1{font-weight:700;letter-spacing:-3px;line-height:1.05}h1 em{font-style:normal;color:#4F82EE}.blue h1 em{color:#0E1420}
.foot{position:absolute;left:84px;right:84px;bottom:64px;display:flex;justify-content:space-between;font-size:32px;font-weight:500}.url{font-weight:700}
.k{display:inline-block;font-size:34px;font-weight:700;letter-spacing:4px;padding:12px 30px;border-radius:44px}
.t{font-weight:600;line-height:1.2;letter-spacing:-1px;margin-top:34px}
"""
def foot(l): return f'<div class="foot"><div>{l}</div><div class="url">draftday.pro</div></div>'
def month():
    wd = ''.join(f'<div style="font-size:28px;font-weight:600;text-align:center">{d}</div>' for d in 'SMTWTFS')
    cells = '<i></i>'*5  # 1 January 2027 is a Friday
    for d in range(1, 32):
        s = 'background:#fff;color:#4F82EE' if d == 1 else 'border:3px solid rgba(255,255,255,.55)'
        cells += f'<div style="height:68px;border-radius:18px;{s};font-size:30px;font-weight:700;display:flex;align-items:center;justify-content:center">{d}</div>'
    return f'<div style="display:grid;grid-template-columns:repeat(7,1fr);gap:11px;margin-top:26px">{wd}{cells}</div>'
def mvf(n, myth, fact):
    return (f'<div class="p white" style="top:0;height:560px;padding-top:72px"><img class="logo" src="{C}">'
            f'<div style="margin-top:64px"><span class="k" style="background:#E6EAF2">MYTH</span></div><div class="t" style="font-size:66px;color:#5B6475">{myth}</div></div>'
            f'<div class="p blue" style="top:560px;bottom:0;padding-top:72px"><span class="k" style="background:#0E1420">FACT</span><div class="t" style="font-size:78px;font-weight:700">{fact}</div></div>'
            + foot(f'{n} / 4'))
L = {
'post24_january': f'<div class="p blue" style="top:0;height:850px;padding-top:72px"><img class="logo" src="{W}"><div style="font-size:52px;font-weight:700;margin-top:44px">January</div>{month()}</div>'
    '<div class="p ink" style="top:850px;bottom:0;padding-top:64px"><h1 style="font-size:96px">New year.<br>Start with <em>one drill.</em></h1></div>' + foot('Self-reported scores.'),
'post25_slide1': f'<div class="p white" style="top:0;height:675px;padding-top:72px"><img class="logo" src="{C}"><h1 style="font-size:190px;position:absolute;bottom:56px">Myth</h1></div>'
    '<div class="p blue" style="top:675px;bottom:0"><h1 style="font-size:190px;margin-top:20px">vs. fact</h1><div style="font-size:50px;font-weight:500;line-height:1.3;margin-top:30px">What self-reported drill scores are, and what they aren’t.</div></div>' + foot('1 / 4 &nbsp; Swipe →'),
'post25_slide2': mvf(2, '“A self-reported score is an official result.”', 'It’s the athlete’s own number. They log it, and it isn’t verified.'),
'post25_slide3': mvf(3, '“You can only compare inside your own sport.”', 'Compare with your age group, other ages, and other sports.'),
'post25_slide4': mvf(4, '“One score tells the whole story.”', 'One score is a start. Tracking it over time shows progress.'),
}
async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(); pg = await br.new_page(viewport={'width': 1080, 'height': 1350})
        for n, h in L.items():
            if len(sys.argv) > 1 and not any(n.startswith(a) for a in sys.argv[1:]): continue
            await pg.set_content(f'<!doctype html><html><head><style>{css}</style></head><body>{h}</body></html>')
            await pg.evaluate('document.fonts.ready'); await pg.screenshot(path=f'out/{n}.png')
        await br.close()
asyncio.run(main())
