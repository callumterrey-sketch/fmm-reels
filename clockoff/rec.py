"""Film Clock Off on the laptop. python3 rec.py"""
import os,re,subprocess,shutil,sys
from playwright.sync_api import sync_playwright
E='/ms-playwright/chromium-1243/chrome-linux64/chrome';W,H=1180,797;FPS=30;D=15
U='file:///home/user/h/app/Clock Off 2027.html?now=2027-01-01T20:10'
T=[(0,2.3,'I told Claude I work shifts. *It built me this.*'),(2.3,6.3,'You text it *your shifts.*'),(6.3,9.6,'It finds every free hour *you’ve got left.*'),(9.6,12.2,'Then it gives you *one job tonight.*'),(12.2,15,'Comment *CLOCK* and I’ll send you it. Free.')]
shutil.rmtree('fr',ignore_errors=True);os.makedirs('fr')
ease=lambda x:1-(1-min(1,max(0,x)))**3
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=E);g=b.new_page(viewport={'width':W,'height':H})
    g.goto(U)
    def cur(): g.add_style_tag(content='#cu{position:fixed;z-index:99;width:26px;height:26px;left:0;top:0;pointer-events:none}')or g.evaluate('''()=>{const c=document.createElement('div');c.id='cu';c.innerHTML='<svg viewBox="0 0 24 24" width="28"><path d="M4 2l15 11-7 1 4 7-3 1.500-4-7-5 5z" fill="#fff" stroke="#000" stroke-width="1.300"/></svg>';document.body.append(c)}''')
    def mv(x,y): g.evaluate('([x,y])=>{const c=document.getElementById("cu");c.style.transform=`translate(${x}px,${y}px)`}',[x,y])
    AN=['4 on 4 off, 6am to 6pm','Monday','1 hour after work, 3 on days off','A small thing that sells online']
    for a in AN: g.fill('#a',a);g.keyboard.press('Enter')
    cur();n=0
    def shot():
        global n
        g.screenshot(path=f'fr/{n:04d}.jpg',type='jpeg',quality=93);n+=1
    N=int(g.text_content('#h'))
    def dash(t):  # t 0..1 reveal
        g.evaluate('([t,N])=>{document.getElementById("h").textContent=Math.round(N*t);const b=[...document.querySelectorAll("#g button")];b.forEach((x,i)=>x.style.opacity=i<=t*b.length?"":"0")}',[t,N])
    for i in range(int(2.3*FPS)): dash(ease(.35+i/40));mv(760+i*1.5,560-i);shot()
    g.evaluate("localStorage.clear()");g.goto(U);cur();mv(820,640)
    def typ(s,fr,hold):
        for i in range(fr): g.evaluate('v=>document.getElementById("a").value=v',s[:round(len(s)*(i+1)/fr)]);shot()
        for i in range(hold): shot()
        g.fill('#a',s);g.keyboard.press('Enter')
    typ(AN[0],36,9);typ(AN[1],9,5);typ(AN[2],24,7);typ(AN[3],20,10)
    k=n;end=int(9.6*FPS)
    while n<end: x=ease((n-k)/48);dash(x);mv(820+40*x,640-30*x);shot()
    bx=g.locator('#go').bounding_box();gx,gy=bx['x']+70,bx['y']+30;s=n
    while n<int(10.35*FPS): x=ease((n-s)/20);mv(860+(gx-860)*x,610+(gy-610)*x);shot()
    g.click('#go');g.evaluate('clearInterval(T.i)');s=n
    while n<int(12.2*FPS): g.evaluate('s=>{const r=T.tot-s;document.getElementById("tt").textContent=Math.floor(r/60)+":"+String(Math.floor(r%60)).padStart(2,"0")}',(n-s)/FPS+.01);shot()
    g.evaluate('T.left-=2400;T.on=false');g.click('#ts');
    while n<D*FPS: mv(gx+20,gy+60);shot()
    # words
    q=b.new_page(viewport={'width':1080,'height':1920})
    for i,(a,z,t) in enumerate(T):
        h=re.sub(r'\*(.+?)\*',r'<b>\1</b>',t)
        open('w.html','w').write(f'<meta charset=utf8><style>@font-face{{font-family:A;src:url(archivo.woff2);font-weight:100 900}}body{{margin:0;background:transparent}}h1{{position:absolute;left:70px;right:70px;top:225px;margin:0;font:840 84px/1.03 A;letter-spacing:-.035em;color:#fff6e6;text-align:center;text-wrap:balance;text-shadow:0 3px 26px #000,0 0 60px #000}}b{{font-weight:840;color:#ffb52e}}</style><h1>{h}</h1>')
        q.goto('file:///home/user/h/app/w.html');q.evaluate('document.fonts.ready');q.wait_for_timeout(200);q.screenshot(path=f'w{i}.png',omit_background=True)
    b.close()
# desk: find the green, cut it out
subprocess.run("convert ../desk.png -resize 2295x ../desk2.png",shell=True,check=True)
import numpy as np;from PIL import Image,ImageFilter
im=np.asarray(Image.open('../desk2.png').convert('RGB')).astype(float);R,G,B=im[...,0],im[...,1],im[...,2]
m=(G>90)&(G>1.45*R)&(G>1.45*B);ys,xs=np.where(m);x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max();print('screen',x0,x1,y0,y1)
a=Image.fromarray((~m*255).astype('uint8')).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.2))
im[...,1]=np.minimum(G,np.maximum(R,B)*1.08);o=Image.fromarray(im.astype('uint8'));o.putalpha(a);o.save('deskcut.png')
w,h=int(x1-x0+7)//2*2,int(y1-y0+7)//2*2
fl=f"color=black:s=2295x4080:r=30:d={D}[k];[0:v]scale={w}:{h}:flags=lanczos[s];[k][s]overlay={x0-3}:{y0-3}[p];[p][1:v]overlay=0:0,zoompan=z='1.36+.2*on/{D*FPS}':x='{(x0+x1)/2}-iw/zoom/2':y='{(y0+y1)/2}-ih/zoom*.55':d=1:s=1080x1920:fps=30,format=yuv420p[v0];"
ins=[];
for i,(a_,z_,t) in enumerate(T): ins+=['-i',f'w{i}.png'];fl+=f"[v{i}][{i+2}:v]overlay=0:0:enable='between(t,{a_},{z_-.001})'[v{i+1}];"
subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i','fr/%04d.jpg','-loop','1','-framerate','30','-t',str(D),'-i','deskcut.png',*ins,'-i','clock.wav','-filter_complex',fl.rstrip(';'),'-map',f'[v{len(T)}]','-map',f'{len(T)+2}:a','-t',str(D),'-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','clock-off.mp4'],check=True)
print('done')
