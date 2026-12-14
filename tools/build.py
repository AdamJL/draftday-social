import asyncio, base64
from playwright.async_api import async_playwright
b=lambda f:'data:image/png;base64,'+base64.b64encode(open(f,'rb').read()).decode()
C,R,W=b('assets/logo_color.png'),b('assets/logo_rev.png'),b('assets/logo_white.png')
css="""*{margin:0;box-sizing:border-box}
body{width:1080px;height:1350px;font-family:Poppins;position:relative;overflow:hidden;padding:84px}
.ink{background:#0E1420;color:#fff}.white{background:#fff;color:#111}.blue{background:#4F82EE;color:#fff}
.logo{height:64px;display:block}
h1{font-weight:700;font-size:124px;line-height:1.04;letter-spacing:-3.5px}
h1 em{font-style:normal;color:#4F82EE}.blue h1 em{color:#0E1420}
.mid{position:absolute;left:84px;right:84px;top:50%;transform:translateY(-50%)}
.foot{position:absolute;left:84px;right:84px;bottom:80px;display:flex;justify-content:space-between;align-items:flex-end;font-size:34px;font-weight:500;line-height:1.3}
.url{font-weight:700}
.sub{font-size:48px;font-weight:500;line-height:1.28;margin-top:44px}
.tag{display:inline-block;font-size:30px;font-weight:700;letter-spacing:4px;margin-bottom:36px;color:#4F82EE}
.dash{position:absolute;right:0;height:14px;border-radius:7px 0 0 7px;background:#4F82EE}
.blue .dash{background:#fff}
.field{margin-top:64px;border:4px solid #C9D0DC;border-radius:24px;padding:44px 48px;display:flex;justify-content:space-between;align-items:center;font-size:46px;font-weight:600}
.ink .field{border-color:#4F82EE;background:#17233A}
.cursor{width:6px;height:60px;background:#111}
.ok{display:flex;align-items:center;gap:16px;color:#8FB2FF}
.dot{width:58px;height:58px;border-radius:50%;background:#4F82EE;display:flex;align-items:center;justify-content:center}
.pill{font-size:32px;font-weight:600;color:#8FB2FF;border:3px solid #4F82EE;border-radius:40px;padding:10px 26px}
.ink .sub{color:#fff}
.rows{margin-top:52px}.rows div{font-size:46px;font-weight:600;padding:26px 0;border-top:3px solid rgba(255,255,255,.55)}\n.pg{font-size:30px;font-weight:600;opacity:.65}"""
dashes='<div class="dash" style="top:100px;width:190px"></div><div class="dash" style="top:150px;width:110px"></div><div class="dash" style="top:200px;width:60px"></div>'
check='<div class="dot"><svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4 13l5 5L20 6"/></svg></div>'
P={
'post4_lastscore':('ink',R,'<div class="tag">PROGRESS</div><h1>Beat your <em>last</em> score.</h1><p class="sub">Log your drills. Track your progress over time.</p>','Self-reported scores.'),
'post5_othersports':('blue',W,'<div class="tag" style="color:#fff">ANY SPORT</div><h1>How do you compare outside your sport?</h1><p class="sub">See your self-reported scores next to athletes in other sports.</p>','Your age group. Other ages.<br>Other sports.'),
'post6_slide1':('white',C,'<div class="tag">FOR PARENTS</div><h1>What “self-reported” means.</h1><p class="sub">A quick guide to DraftDay scores.</p>','1 / 4 &nbsp; Swipe →'),
'post6_slide2':('ink',R,'<div class="tag">ON THEIR OWN</div><h1>Your athlete runs the drills.</h1><p class="sub">Then logs the score themselves.</p>','2 / 4'),
'post6_slide3':('blue',W,'<div class="tag" style="color:#fff">THE NUMBER</div><h1>It’s their own report.</h1><div class="rows"><div>Logged by the athlete</div><div>Not verified</div><div>Labeled self-reported</div></div>','3 / 4'),
'post6_slide4':('white',C,'<h1>Use it to <em>track</em> and <em>compare.</em></h1><p class="sub">Progress over time, plus how they stack up by age group and sport.</p>','4 / 4'),
'story1_newweek':('ink',R,'<h1>New week.<br><em>New numbers.</em></h1><p class="sub">Run the drills. Log your scores.</p>','Self-reported scores.',1920),
'story2_compare':('blue',W,'<h1>Your age group. Other ages. Other sports.</h1><p class="sub">See how you compare.</p>','Self-reported scores.',1920),
'story3_parents':('white',C,'<div class="tag">FOR PARENTS</div><h1>Watch their progress add up.</h1><p class="sub">Track self-reported drill scores over time.</p>','Self-reported scores.',1920),
'post7_everyage':('blue',W,'<div class="tag" style="color:#fff">ANY AGE</div><h1>Every age group has a starting point.</h1><p class="sub">Log your self-reported scores and see where you stand in yours.</p>','Track progress.<br>Compare by age.'),
'post8_slide1':('ink',R,'<div class="tag">ONE SCORE</div><h1>Three ways to <em>see it.</em></h1><p class="sub">Log a drill score once. Compare it three ways.</p>','1 / 5 &nbsp; Swipe →'),
'post8_slide2':('white',C,'<div class="tag">WAY 1</div><h1>Against your <em>age group.</em></h1><p class="sub">See where you stand among athletes your age.</p>','2 / 5'),
'post8_slide3':('blue',W,'<div class="tag" style="color:#fff">WAY 2</div><h1>Against other ages.</h1><p class="sub">See how your numbers look next to older and younger athletes.</p>','3 / 5'),
'post8_slide4':('ink',R,'<div class="tag">WAY 3</div><h1>Against <em>other sports.</em></h1><p class="sub">See how you measure up outside your own sport.</p>','4 / 5'),
'post8_slide5':('white',C,'<h1>Log yours. <em>See all three.</em></h1><p class="sub">Scores on DraftDay are self-reported by athletes.</p>','5 / 5'),
'post9_offseason':('white',C,'<div class="tag">OFF-SEASON</div><h1>The off&#8209;season <em>counts</em> too.</h1><p class="sub">Run the drills on your own, log the scores, and track how they change.</p>','Self-reported scores.'),
'story4_yournumbers':('blue',W,'<h1>Your sport. Your age. Your numbers.</h1><p class="sub">Log your self-reported scores.</p>','Self-reported scores.',1920),
'story5_runitagain':('ink',R,'<h1>Run it again.<br><em>See what changed.</em></h1><p class="sub">Track your self-reported scores over time.</p>','Self-reported scores.',1920),
'story6_coaches':('white',C,'<div class="tag">FOR COACHES</div><h1>Progress your athletes can see.</h1><p class="sub">They log their own scores and track them over time.</p>','Self-reported scores.',1920),
'post10_slide1':('ink',R,'<div class="tag">PROGRESS</div><h1>Same drill. <em>Months apart.</em></h1><p class="sub">The simplest way to see progress.</p>','1 / 4 &nbsp; Swipe →'),
'post10_slide2':('white',C,'<div class="tag">NOW</div><h1>Run it. <em>Log it.</em></h1><p class="sub">Your first self-reported score is your starting point.</p>','2 / 4'),
'post10_slide3':('blue',W,'<div class="tag" style="color:#fff">LATER</div><h1>Run it again. Log it again.</h1><p class="sub">Same drill, same way, a few months later.</p>','3 / 4'),
'post10_slide4':('ink',R,'<h1>See the <em>change.</em></h1><p class="sub">Track your self-reported scores over time at draftday.pro</p>','4 / 4'),
'post11_baseline':('white',C,'<div class="tag">LONG WEEKEND</div><h1>A good week to set a <em>baseline.</em></h1><p class="sub">Run the drills on your own and log where you’re starting.</p>','Self-reported scores.'),
'post12_slide1':('blue',W,'<div class="tag" style="color:#fff">FOR COACHES</div><h1>Numbers your athletes own.</h1><p class="sub">How DraftDay works for your team.</p>','1 / 4 &nbsp; Swipe →'),
'post12_slide2':('white',C,'<div class="tag">ON THEIR OWN</div><h1>They run the <em>drills.</em></h1><p class="sub">On their own time, on their own field.</p>','2 / 4'),
'post12_slide3':('ink',R,'<div class="tag">SELF-REPORTED</div><h1>They log their <em>own</em> scores.</h1><p class="sub">Every score on DraftDay is self-reported by the athlete.</p>','3 / 4'),
'post12_slide4':('blue',W,'<h1>They track and <em>compare.</em></h1><div class="rows"><div>Progress over time</div><div>Their age group and other ages</div><div>Other sports</div></div>','4 / 4'),
'post13_startingline':('ink',R,'<div class="tag">YOUR AGE GROUP</div><h1>Know your <em>starting line.</em></h1><p class="sub">Log your first self-reported scores and see where you stand among athletes your age.</p>','Track progress.<br>Compare by age.'),
'story7_runlogcompare':('ink',R,'<h1>Run it.<br>Log it.<br><em>Compare it.</em></h1><p class="sub">Your self-reported drill scores, by age and sport.</p>','Self-reported scores.',1920),
'story8_parents':('blue',W,'<div class="tag" style="color:#fff">FOR PARENTS</div><h1>See where they stand in their age group.</h1><p class="sub">Based on the scores they log themselves.</p>','Self-reported scores.',1920),
'story9_onefield':('white',C,'<h1>One field. <em>Your</em> drills.</h1><p class="sub">Run them on your own. Log your scores.</p>','Self-reported scores.',1920),
'post14_yearend':('ink',R,'<div class="tag">DECEMBER</div><h1>Finish the year with a <em>number.</em></h1><p class="sub">Run the drills on your own and log a self-reported score to compare against next year.</p>','Track progress.<br>Compare by age.'),
'post15_slide1':('white',C,'<div class="tag">FOR PARENTS</div><h1>A simple monthly <em>check-in.</em></h1><p class="sub">Three steps to track your athlete’s progress.</p>','1 / 4 &nbsp; Swipe →'),
'post15_slide2':('blue',W,'<div class="tag" style="color:#fff">STEP 1</div><h1>Pick the drills.</h1><p class="sub">Use the same ones each month so the numbers line up.</p>','2 / 4'),
'post15_slide3':('ink',R,'<div class="tag">STEP 2</div><h1>They run them <em>on their own.</em></h1><p class="sub">Then they log the scores themselves. Every score is self-reported.</p>','3 / 4'),
'post15_slide4':('white',C,'<div class="tag">STEP 3</div><h1>Compare.</h1><div class="rows" style="color:#111"><div style="border-color:#C9D0DC">Against last month</div><div style="border-color:#C9D0DC">Against their age group</div><div style="border-color:#C9D0DC">Across other sports</div></div>','4 / 4'),
'story10_pickadrill':('ink',R,'<h1>Pick a drill.<br><em>Log a number.</em></h1><p class="sub">Your self-reported scores, tracked over time.</p>','Self-reported scores.',1920),
'post16_pointto':('white',C,'<div class="tag">FOR PARENTS</div><h1>Progress you can <em>point to.</em></h1><p class="sub">Your athlete logs self-reported drill scores. You both watch them change over time.</p>','Track progress.<br>Compare by age.'),
'post17_slide1':('ink',R,'<div class="tag">3 HABITS</div><h1>Make your numbers <em>easier to compare.</em></h1><p class="sub">Simple habits for logging self-reported scores.</p>','1 / 5 &nbsp; Swipe →'),
'post17_slide2':('white',C,'<div class="tag">HABIT 1</div><h1>Same drill. <em>Same setup.</em></h1><p class="sub">Run it the same way each time so the numbers line up.</p>','2 / 5'),
'post17_slide3':('blue',W,'<div class="tag" style="color:#fff">HABIT 2</div><h1>Log it right away.</h1><p class="sub">Write the score down while it’s fresh.</p>','3 / 5'),
'post17_slide4':('ink',R,'<div class="tag">HABIT 3</div><h1>Keep the number <em>honest.</em></h1><p class="sub">It’s your progress. An honest score is the only one worth tracking.</p>','4 / 5'),
'post17_slide5':('white',C,'<h1>Then <em>compare.</em></h1><div class="rows" style="color:#111"><div style="border-color:#C9D0DC">Against your last score</div><div style="border-color:#C9D0DC">Against your age group</div><div style="border-color:#C9D0DC">Across other sports</div></div>','5 / 5'),
'post18_saturday':('blue',W,'<div class="tag" style="color:#fff">WEEKEND</div><h1>Free Saturday? Set a number.</h1><p class="sub">Run a drill on your own, log your self-reported score, and see where it lands in your age group.</p>','Self-reported scores.'),
'post19_slide1':('blue',W,'<div class="tag" style="color:#fff">FOR COACHES</div><h1>Self-reported. Still useful.</h1><p class="sub">How athletes can use their own numbers.</p>','1 / 4 &nbsp; Swipe →'),
'post19_slide2':('white',C,'<div class="tag">A STARTING POINT</div><h1>Where they are <em>today.</em></h1><p class="sub">Their first logged score is a baseline to build from.</p>','2 / 4'),
'post19_slide3':('ink',R,'<div class="tag">A RECORD</div><h1>Progress they can <em>see.</em></h1><p class="sub">Log the same drills again later and the change is easy to spot.</p>','3 / 4'),
'post19_slide4':('blue',W,'<div class="tag" style="color:#fff">A WIDER VIEW</div><h1>How they compare.</h1><div class="rows"><div>Their age group</div><div>Other ages</div><div>Other sports</div></div>','4 / 4 &nbsp; Scores are self-reported, not verified.'),
'story11_yourpace':('blue',W,'<h1>Your number.<br>Your pace.</h1><p class="sub">Track your self-reported scores over time.</p>','Self-reported scores.',1920),
'story12_askthem':('white',C,'<div class="tag">FOR PARENTS</div><h1>Ask them about their <em>numbers.</em></h1><p class="sub">Then see how they compare by age group and sport.</p>','Self-reported scores.',1920),
'story13_newscore':('ink',R,'<h1>Same drill.<br><em>New score?</em></h1><p class="sub">Log it and see what changed.</p>','Self-reported scores.',1920),
'post20_lastmonth':('white',C,'<div class="tag">FOR PARENTS</div><h1>Start with <em>last month.</em></h1><p class="sub">The first comparison is their own self-reported score from before. Age group and other sports come next.</p>','Track progress.<br>Compare by age.'),
'post21_slide1':('ink',R,'<div class="tag">FOR PARENTS</div><h1>Keep their numbers <em>positive.</em></h1><p class="sub">Four simple ways to talk about self-reported scores.</p>','1 / 5 &nbsp; Swipe →'),
'post21_slide2':('white',C,'<div class="tag">TIP 1</div><h1>Compare to <em>their own</em> last score first.</h1><p class="sub">Progress over time is the headline.</p>','2 / 5'),
'post21_slide3':('blue',W,'<div class="tag" style="color:#fff">TIP 2</div><h1>Celebrate the logging.</h1><p class="sub">Showing up and running the drill counts, whatever the number.</p>','3 / 5'),
'post21_slide4':('ink',R,'<div class="tag">TIP 3</div><h1>Keep it <em>honest.</em></h1><p class="sub">Self-reported scores only help when they’re accurate.</p>','4 / 5'),
'post21_slide5':('white',C,'<div class="tag">TIP 4</div><h1>Let them set the <em>pace.</em></h1><p class="sub">Their drills, their scores, their progress.</p>','5 / 5'),
'post22_twosports':('blue',W,'<div class="tag" style="color:#fff">MULTI-SPORT</div><h1>Play more than one sport?</h1><p class="sub">Log your self-reported drill scores and see how you compare across sports.</p>','Your age group. Other ages.<br>Other sports.'),
'post23_slide1':('white',C,'<div class="tag">FOR COACHES</div><h1>A simple <em>off-season</em> routine.</h1><p class="sub">Four steps for your athletes.</p>','1 / 5 &nbsp; Swipe →'),
'post23_slide2':('ink',R,'<div class="tag">STEP 1</div><h1>Pick the drills <em>together.</em></h1><p class="sub">Same drills for everyone keeps it simple.</p>','2 / 5'),
'post23_slide3':('blue',W,'<div class="tag" style="color:#fff">STEP 2</div><h1>They run them on their own.</h1><p class="sub">Then log their own scores. Every score is self-reported.</p>','3 / 5'),
'post23_slide4':('white',C,'<div class="tag">STEP 3</div><h1>Check back in a <em>few weeks.</em></h1><p class="sub">Same drills, logged again.</p>','4 / 5'),
'post23_slide5':('ink',R,'<div class="tag">STEP 4</div><h1>Talk about <em>progress.</em></h1><p class="sub">What changed since last time, and how it compares by age group and sport.</p>','5 / 5'),
'story14_beatyours':('ink',R,'<h1>One number to beat:<br><em>your own.</em></h1><p class="sub">Track your self-reported scores over time.</p>','Self-reported scores.',1920),
'story15_parents':('white',C,'<div class="tag">FOR PARENTS</div><h1>Celebrate the <em>logging.</em></h1><p class="sub">Not just the number.</p>','Self-reported scores.',1920),
'story16_twosports':('blue',W,'<h1>Two sports?<br>Compare across both.</h1><p class="sub">Log your self-reported drill scores.</p>','Self-reported scores.',1920),
}
async def main():
  async with async_playwright() as p:
    br=await p.chromium.launch(); pg=await br.new_page(viewport={'width':1080,'height':1350})
    import sys
    for n,v in P.items():
      if len(sys.argv)>1 and not any(n.startswith(a) for a in sys.argv[1:]): continue
      t,l,m,f=v[:4]; h=v[4] if len(v)>4 else 1350
      await pg.set_viewport_size({'width':1080,'height':h})
      st='' if h==1350 else '<style>body{height:1920px;padding:260px 84px}.foot{bottom:300px}.dash{margin-top:180px}</style>'
      await pg.set_content(f'<!doctype html><html><head><style>{css}</style>{st}</head><body class="{t}">{dashes}<img class="logo" src="{l}"><div class="mid">{m}</div><div class="foot"><div>{f}</div><div class="url">draftday.pro</div></div></body></html>')
      await pg.evaluate('document.fonts.ready'); await pg.screenshot(path=f'out/{n}.png',full_page=False)
    await br.close()
asyncio.run(main())
