import glob,json
from playwright.sync_api import sync_playwright
U='file:///home/user/h/app/Clock Off 2027.html?now=2027-01-01T20:10'
with sync_playwright() as p:
    b=p.chromium.launch()
    g=b.new_page(viewport={'width':1440,'height':900});er=[];g.on('pageerror',lambda e:er.append(str(e)));g.goto(U)
    T=['4 on 4 off, 6am to 6pm','mon-fri 9-5','Mon to Thu nights, 10pm to 6am','I do 5 on 2 off 7:30-4','tuesday, thursday and saturday 10am till 8pm','4x4 nights','nine to five','dunno','6-2 monday to friday','2pm to 10pm Mon to Fri','Mon to Fri, 7 to 3.30']
    for t in T: print(t,'=>',g.evaluate('t=>JSON.stringify(shifts(t))',t))
    for t in ['Monday','4 Jan','today','fri 8th','Jan 11','8/1']: print(t,g.evaluate('t=>day(t)',t))
    for t in ['1 hour after work, 3 on days off','30 min after work, 2 hours on days off','an hour','0 after work, 4 on days off']: print(t,g.evaluate('t=>JSON.stringify(hours(t))',t))
    g.screenshot(path='o.png')
    for a in ['4 on 4 off, 6am to 6pm','4 Jan','1 hour after work, 3 on days off','A small thing that sells online']: g.fill('#a',a);g.keyboard.press('Enter')
    print(g.text_content('#h'),g.text_content('#tn'),g.evaluate('[document.documentElement.scrollWidth,document.documentElement.scrollHeight]'))
    g.screenshot(path='d.png')
    g.fill('#ji','Write the first post');g.keyboard.press('Enter');g.click('#go');g.wait_for_timeout(1200);g.screenshot(path='t.png');g.evaluate('T.left-=1800');g.click('#ts');print(g.text_content('#yt'),g.text_content('#h'));g.click('#dn');print(g.text_content('#job'));g.reload();print(g.text_content('#yt'),er)
    m=b.new_page(viewport={'width':390,'height':844});m.goto(U)
    for a in ['mon-fri 9-5','1 hour after work, 3 on days off','x']: m.fill('#a',a);m.keyboard.press('Enter')
    print('m',m.evaluate('document.documentElement.scrollWidth'));m.screenshot(path='m.png',full_page=True)
