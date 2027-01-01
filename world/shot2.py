from playwright.sync_api import sync_playwright as P
import json
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);er=[];net=[]
    cx=b.new_context(viewport={'width':1280,'height':800},permissions=['clipboard-read','clipboard-write']);g=cx.new_page();g.set_default_timeout(120000)
    g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:m.type=='error' and er.append(m.text[:200]));g.on('request',lambda r:net.append(r.url[:60]) if r.url.startswith('http') else 0)
    U='file:///home/claude/world/product/Your%20Business%20Island.html'
    def snap(n,w=4000):g.evaluate('()=>{__w.fly.t=1}');g.wait_for_timeout(w);g.screenshot(path=n+'.png',timeout=120000)
    g.goto(U);g.wait_for_function('window.__w',timeout=120000);g.wait_for_timeout(5000);snap('p1')
    g.click('#mb');g.click('#mk .y >> nth=0');c=g.evaluate('navigator.clipboard.readText()');print('copied',len(c),c[-60:]);snap('p2',1500)
    for bad in ['hello','{"name":"x",}','{"a":1}']:g.fill('#pb',bad);g.click('text=Build my island');print(bad,'->',g.inner_text('.mkE'))
    mine={"name":"Dave's <b>van</b> washing","money":"£","goal":"2,000","made":0,"sales":0,"visits":0,"clicks":0,"ai":"ChatGPT","channels":[{"name":"Facebook","views":320,"followers":41}],"posts":[{"title":"Before and after","views":210,"channel":1}],"booked":[],"products":[{"name":"Small van","price":25,"visits":0,"sold":0}],"you":["Ring the garage"],"workers":[],"done":[],"missing":[{"name":"Quotes","does":"Writes a quote from a photo."}],"steps":{"reel":[{"who":"you","thing":"make","do":"Film the dirt","why":"Ten seconds."},{"who":"ai","thing":"write","do":"Write the caption","why":"Three to pick from."},{"who":"auto","thing":"send","do":"Post it","why":"At 6pm."}],"num":"bad"}}
    g.fill('#pb','Here you go!\n```json\n'+json.dumps(mine)+'\n```\nEnjoy');g.click('text=Build my island');g.wait_for_timeout(1000);print(g.title(),'|',g.inner_text('#hd').replace('\n',' / '));snap('p3')
    g.evaluate('__w.enter("reel")');snap('p4');g.click('#ot');g.evaluate('__w.pick("you")');g.wait_for_timeout(800);g.click('#cd li button >> nth=0');g.wait_for_timeout(500);print(g.inner_text('#cd')[:200])
    for k in ['cl','post','view','link','shop','bank','num','hire','lib']:g.evaluate(f'__w.pick("{k}")');g.wait_for_timeout(250);print('--',g.inner_text('#cd').replace('\n',' | ')[:330])
    g.reload();g.wait_for_function('window.__w',timeout=120000);g.wait_for_timeout(3000);g.click('#mb');g.click('#mk .y >> nth=0');print('UPD',g.evaluate('navigator.clipboard.readText()')[:90]);g.click('#mx');print('after reload:',g.title(),g.inner_text('#b2'),g.inner_text('#mb'))
    g.set_viewport_size({'width':390,'height':844});g.wait_for_timeout(1500);g.click('#ab');g.click('#mb');snap('p5');g.click('#mx');snap('p6')
    print('ERR',er[:6],'NET',net[:4]);b.close()
