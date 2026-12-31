"""Idea reels: receipt, phone, board. python3 shift.py look|render NAME...  specs in shift/NAME.json"""
import json,sys,os,subprocess,glob,wave,numpy as np
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));os.chdir(H);os.makedirs('out',exist_ok=True)
EX=(glob.glob('/opt/pw-browsers/chromium*/chrome-linux*/chrome')+[None])[0];sr=44100
def sound(s,out):
    D=s['D'];N=int(sr*D);o=np.zeros(N+sr*3);g=np.random.default_rng(s['seed']);q=lambda l:np.arange(int(l*sr))/sr;mf=lambda m:440*2**((m-69)/12)
    def put(x,a,v):
        if a<0: x=x[int(-a*sr):];a=0
        i=int(a*sr);x=x[:max(0,len(o)-i)];o[i:i+len(x)]+=x*v
    nz=lambda l,d:np.diff(g.normal(size=int(l*sr)),prepend=0)*np.exp(-q(l)*d)
    P=[[[45,57,60,64],[41,53,57,60],[48,55,60,64],[43,55,59,62]],[[50,57,62,65],[46,53,58,62],[41,53,57,60],[48,55,60,64]],[[40,52,55,59],[36,52,55,60],[43,50,55,59],[38,50,54,57]]][s['seed']%3];bt=.5
    for b in range(int(D/bt)+1):
        c=P[(b//4)%4];t=b*bt;x=q(.4);put(np.sin(2*np.pi*np.cumsum(45+120*np.exp(-x*32))/sr)*np.exp(-x*9),t,.6)
        if b%2: put(nz(.14,26),t,.14)
        put(nz(.04,95),t+bt/2,.08);x=q(.5);put(np.sign(np.sin(2*np.pi*mf(c[0]-12)*x))*.4*np.exp(-x*4),t,.16);put(np.sin(2*np.pi*mf(c[0]-12)*x)*np.exp(-x*3),t+bt/2,.24)
        for k in (0,1): x=q(.35);put((np.sin(2*np.pi*mf(c[1+(b*2+k)%3]+12)*x)+.3*np.sin(4*np.pi*mf(c[1+(b*2+k)%3]+12)*x))*np.exp(-x*9),t+k*bt/2,.06)
    for a,v in s.get('hits',[]):
        x=q(.7);put(np.sin(2*np.pi*np.cumsum(38+180*np.exp(-x*22))/sr)*np.exp(-x*5),a,v);put(nz(.25,14),a,.5*v);r=q(.4);put(nz(.4,0)*(r/.4)**3,a-.4,.14*v)
    if 'ticks' in s:
        a,b,d=s['ticks'];t=a
        while t<b: put(nz(.05,60)*(1+np.sign(np.sin(2*np.pi*190*q(.05)))),t,.2);t+=d/2
    for a in s.get('pings',[]):
        for m,d in((84,0),(91,.07)): x=q(.5);put(np.sin(2*np.pi*mf(m)*x)*np.exp(-x*9),a+d,.17)
    for a,d,n in s.get('flaps',[]):
        for i in range(n):
            for k in range(3): put(nz(.03,140),a+i*d+k*.05,.6)
    o=np.tanh(o[:N]*1.25);o*=.84/abs(o).max();o[-int(.3*sr):]*=np.linspace(1,0,int(.3*sr))
    w=wave.open(out,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((o*32767).astype('<i2').tobytes())
mode,names=sys.argv[1],sys.argv[2:]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=EX,args=['--allow-file-access-from-files']);g=b.new_page(viewport={'width':1080,'height':1920});g.on('pageerror',lambda e:print('ERR',e));g.goto('file://'+H+'/shift.html');g.evaluate('Promise.all(["800 50px A"].map(f=>document.fonts.load(f)))')
    for n in names:
        s=json.load(open(f'shift/{n}.json'));s.update(D=15.2,seed=s['i'],hits=[[2.0,.5],[8.85,.9],[11.85,.8]],pings=[2.5,3.9,5.5,6.9]);print(n,g.evaluate('s=>load(s)',s));g.wait_for_timeout(600);D=s['D']
        if mode=='look':
            fs=[]
            for t in (0,2.2,4.6,8.3,9.6,11.4,13.2): g.evaluate('t=>go(t)',t);f=f'/tmp/q{len(fs)}.png';g.screenshot(path=f);fs.append(f)
            subprocess.run(['montage',*fs,'-resize','250x','-tile','7x1','-geometry','+4+0',f'out/{n}.jpg'],check=True);continue
        sound(s,f'/tmp/{n}.wav');t=f'out/{n}.tmp.mp4'
        e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-i',f'/tmp/{n}.wav','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',t],stdin=subprocess.PIPE)
        for k in range(int(D*30)): g.evaluate('t=>go(t)',k/30);e.stdin.write(g.screenshot(type='jpeg',quality=92))
        e.stdin.close();assert e.wait()==0;os.rename(t,f'out/{n}.mp4');print(n,flush=True)
    b.close()
