"""Game footage on top, business line over it. python3 bridge.py  -> out/one-person-game.mp4"""
import os,subprocess,sys,re
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));os.chdir(H)
src=open('shift.py').read().split("mode,names=")[0];ns={'__file__':H+'/shift.py'};exec(src,ns)
# clip, start, length, line
B=[('hero2',2.2,2.6,'One person and Claude made *these games.*',118),
   ('scuttle',4.2,2.6,'I fix machines all day. I made these *after work.*',104),
   ('hero2',8.2,2.4,'It’s the same AI you ask for *recipes.*',110),
   ('hero2',12.6,2.5,'Now it’s helping me start *a business.*',110),
   ('scuttle',12.0,3.4,'What could yours *do tonight?*',118)]
D=sum(b[2] for b in B)
css="""@font-face{font-family:A;src:url('file://%s/archivo.woff2');font-weight:100 900}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;font-family:A;background:transparent}
h1{position:absolute;left:64px;right:64px;top:230px;height:360px;display:flex;align-items:flex-end;font-weight:850;line-height:.98;letter-spacing:-.035em;color:#FFF3E2}
h1 b{color:#FFB000;font-weight:850}p{position:absolute;left:64px;right:150px;top:1290px;background:#0B0704E6;padding:26px 30px;border-radius:22px;font-size:46px;font-weight:650;line-height:1.2;color:#FFF3E2}p b{color:#FFB000}"""%H
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=ns['EX'],args=['--allow-file-access-from-files']);g=b.new_page(viewport={'width':1080,'height':1920})
    for i,(c,a,l,t,s) in enumerate(B):
        foot='<p>Tap my name, then the link.<br><b>The shop’s at £0. Follow to see when it changes.</b></p>' if i==len(B)-1 else ''
        open('/tmp/b.html','w').write(f'<meta charset=utf8><style>{css}</style><h1 style="font-size:{s}px"><span>'+re.sub(r'\*(.+?)\*',r'<b>\1</b>',t)+f'</span></h1>{foot}')
        g.goto('file:///tmp/b.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(200);g.screenshot(path=f'/tmp/b{i}.png',omit_background=True)
    b.close()
cmd=['ffmpeg','-v','error','-y'];fl='';t=0;hits=[]
for i,(c,a,l,_,_) in enumerate(B):
    cmd+=['-ss',str(a),'-t',str(l),'-i',f'footage/{c}.mp4','-i',f'/tmp/b{i}.png']
    fl+=f"[{2*i}:v]fps=30,crop=ih*0.95:ih,scale=1080:1136:flags=lanczos,pad=1080:1920:0:620:0x0B0704,setsar=1[v{i}];[v{i}][{2*i+1}:v]overlay=0:0,trim=duration={l},setpts=PTS-STARTPTS[o{i}];"
    hits.append([max(t,.02),.9]);t+=l
ns['sound'](dict(D=D,seed=7,hits=hits),'/tmp/b.wav')
fl+=''.join(f'[o{i}]' for i in range(len(B)))+f'concat=n={len(B)}:v=1[v]'
cmd+=['-i','/tmp/b.wav','-filter_complex',fl,'-map','[v]','-map',f'{2*len(B)}:a','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart','out/one-person-game.mp4']
subprocess.run(cmd,check=True)
