import sys,json,re
from playwright.sync_api import sync_playwright as P
want=sys.argv[1:] or ['day','night','phone']
stub=open('/home/claude/live/stub.js').read()
posts=json.load(open('posts.json'))
stub=stub.replace("results:[]","results:"+json.dumps(posts)+".filter(x=>x.p==i.creatorRef.platform).map(x=>({title:x.c,contentUrl:x.u,publishedAt:x.d,metrics:{viewCount:x.v,likeCount:x.l,commentCount:x.m}}))").replace("eden_search_social_content:()=>","eden_search_social_content:i=>")
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);er=[]
    def page(w,h):
        g=b.new_page(viewport={'width':w,'height':h});g.set_default_timeout(120000);g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:m.type in('error','warning') and 'GPU stall' not in m.text and er.append(m.text[:300]))
        g.route('**/*',lambda r:(lambda u:r.fulfill(path='/home/claude/world/node_modules/three'+u.split('three@0.170.0')[1],content_type='text/javascript') if 'three@0.170.0' in u else r.fulfill(path='/home/claude/world/'+(u.split('/')[-1] or 'index.html')) if 'x.test' in u else r.fulfill(body="@font-face{font-family:Archivo;font-weight:100 900;src:url(http://x.test/archivo.woff2)}",content_type='text/css') if 'googleapis' in u else r.abort())(r.request.url))
        g.add_init_script(stub);g.goto('http://x.test/index.html');g.wait_for_function('window.__w',timeout=120000);g.wait_for_timeout(1500)
        g.evaluate('()=>{const f=__w.fly;f.t=1}');g.wait_for_timeout(6000);return g
    def snap(g,n):g.evaluate('()=>{__w.fly.t=1}');g.wait_for_timeout(3500);g.screenshot(path=n+'.png',timeout=120000)
    if 'phone' in want:
        g=page(390,844);snap(g,'phone');g.evaluate('__w.pick("shop")');snap(g,'phone2');g.close()
    if set(want)&{'day','night','near','tour'}:
        g=page(1280,800)
        if 'day' in want:snap(g,'day')
        if 'night' in want:g.click('#nb');g.wait_for_timeout(9000);snap(g,'night');g.click('#nb');g.wait_for_timeout(9000)
        if 'near' in want:
            for k in ['cl','you','reel','post','view','link','shop','bank','num','hire']:g.evaluate(f'__w.pick("{k}")');snap(g,'n_'+k)
    if 'in' in want:
        g=page(1280,800);snap(g,'day')
        for k in ['reel','num','shop','cl','view']:g.evaluate(f'__w.enter("{k}")');snap(g,'i_'+k)
        g.click('#ot');snap(g,'back');g.evaluate('__w.show("run")');snap(g,'run');g.evaluate('__w.pick("lib")');snap(g,'lib');g.evaluate('__w.pick("reel")');snap(g,'how');g.close()
        g=page(390,844);snap(g,'phone');g.evaluate('__w.enter("num")');snap(g,'pin');g.close();g=b.new_page()
    if 'tour' in want:
        g=page(1280,800);g.click('#tb');g.evaluate('__w.fly.t=1');g.wait_for_timeout(2500);g.screenshot(path='tour.png',timeout=120000);print(g.inner_text('#cp'));g.click('#tb');print('ended',g.is_hidden('#cp'));g.evaluate('__w.pick("num")');g.click('#cd .y >> nth=0');g.click('text=Press again to confirm');g.wait_for_timeout(3000);print(g.evaluate('__calls.filter(x=>x[1]=="fire_trigger")'),g.inner_text('#cd')[:230]);snap(g,'on')
    print('ERR',list(dict.fromkeys(er))[:12]);b.close()
