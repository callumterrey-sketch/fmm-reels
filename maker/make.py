"""Reel maker. python3 make.py look NAME...  -> contact sheet out/NAME.jpg.  python3 make.py render NAME... -> out/NAME.mp4
Each specs/NAME.json is {"caption":..., "scenes":[...]}. See README.md."""
import json,sys,os,subprocess,glob,wave,hashlib,shutil,numpy as np
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));os.chdir(H);os.makedirs('out',exist_ok=True)
EX=(glob.glob('/opt/pw-browsers/chromium*/chrome-linux*/chrome')+[None])[0]
def frames(sc):
    F={}
    for s in sc:
        if 'clip' not in s: continue
        k=f"{s['clip']}@{s['from']}";n=int(s['d']*30*s.get('sp',1))+2;d=f"/tmp/fr/{hashlib.md5((k+str(n)).encode()).hexdigest()[:10]}"
        if not os.path.isdir(d):
            os.makedirs(d);src=f"footage/{s['clip']}.mp4";vf='fps=30,scale=-2:%d'%(850 if s.get('panel') else 1280)
            if s['clip'].endswith('.jpg'): shutil.copy('img/'+s['clip'],d+'/0001.jpg')
            else: subprocess.run(['ffmpeg','-v','error','-ss',str(s['from']),'-i',src,'-frames:v',str(n),'-vf',vf,'-q:v','3',d+'/%04d.jpg'],check=True)
        F[k]=['file://'+x for x in sorted(glob.glob(d+'/*.jpg'))]
    return F
def sound(sc,out,seed):
    sr=44100;D=sum(s['d'] for s in sc);N=int(sr*D);o=np.zeros(N+sr*2);g=np.random.default_rng(seed)
    P=[[[57,60,64,69],[53,57,60,65],[48,55,60,64],[55,59,62,67]],[[50,57,62,65],[46,53,58,62],[53,57,60,65],[48,55,60,64]],[[52,59,64,67],[48,55,60,64],[55,59,62,67],[50,57,62,66]]][seed%3]
    bt=[.5,.46,.54][seed//3%3];mf=lambda m:440*2**((m-69)/12)
    def put(x,a,v):
        i=max(0,int(a*sr));x=x[:max(0,len(o)-i)];o[i:i+len(x)]+=x*v
    q=lambda l:np.arange(int(l*sr))/sr
    tone=lambda f,l,dec:(lambda t:sum(a*np.sin(2*np.pi*f*(k+1)*t) for k,a in enumerate((1,.4,.15)))*np.exp(-t*dec)*np.minimum(1,t*300))(q(l))
    kick=(lambda t:np.sin(2*np.pi*np.cumsum(46+130*np.exp(-t*34))/sr)*np.exp(-t*9))(q(.45))
    noise=lambda l,dec:np.diff(g.normal(size=int(l*sr)),prepend=0)*np.exp(-q(l)*dec)
    put(kick,0,.9);put(tone(mf(P[0][0]-12),1.2,2.5),0,.35)
    for b in range(int(D/bt)):
        t=b*bt;c=P[(b//4)%4];put(kick,t,.6)
        if b%2: put(noise(.16,26),t,.15)
        put(noise(.05,90),t+bt/2,.07);put(tone(mf(c[0]-24),bt*.9,3.2),t,.24)
        for k in range(2): put(tone(mf(c[(b*2+k)%4]+12),.6,7),t+k*bt/2,.07)
    a=0
    for s in sc:
        if a: t=q(.34);put(noise(.34,0)*np.sin(np.pi*t/.34)**2,a-.17,.16)
        if s.get('ask'):
            n=len(s['ask']);ty=s.get('ty') or min(s['d']*.42,n/42)
            for k in range(int(ty*13)): put(noise(.02,240),a+k/13+g.uniform(0,.02),.34)
            for j in range(len(s.get('ans',[]))): put(tone(mf(81+j*2),.3,12),a+ty+.35+j*s.get('gap',.42),.1)
        for j in range(len(s.get('rows',[]))): put(tone(mf(76+j*2),.3,12),a+.2+j*s.get('gap',.5),.12)
        a+=s['d']
    o=np.tanh(o[:N]*1.25);o*=.82/abs(o).max();o[-int(.25*sr):]*=np.linspace(1,0,int(.25*sr))
    w=wave.open(out,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((o*32767).astype('<i2').tobytes())
mode,names=sys.argv[1],sys.argv[2:]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=EX,args=['--allow-file-access-from-files']);g=b.new_page(viewport={'width':1080,'height':1920});g.goto('file://'+H+'/page.html')
    for n in names:
        sc=json.load(open(f'specs/{n}.json'))['scenes'];g.evaluate('([a,b])=>load(a,b)',[sc,frames(sc)]);D=sum(s['d'] for s in sc)
        if mode=='look':
            a=0;fs=[]
            for i,s in enumerate(sc):
                for u in ([.0] if i==0 else [])+[s['d']*.95]:
                    g.evaluate('t=>go(t)',a+u);f=f'/tmp/lk{len(fs)}.png';g.screenshot(path=f);fs.append(f)
                a+=s['d']
            subprocess.run(['montage',*fs,'-resize','400x','-tile',f'{len(fs)}x1','-geometry','+6+0',f'out/{n}.jpg'],check=True);continue
        sound(sc,f'/tmp/{n}.wav',int(hashlib.md5(n.encode()).hexdigest(),16)%9)
        t=f'out/{n}.tmp.mp4';e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-i',f'/tmp/{n}.wav','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',t],stdin=subprocess.PIPE)
        for k in range(int(D*30)): g.evaluate('t=>go(t)',k/30);e.stdin.write(g.screenshot(type='jpeg',quality=92))
        e.stdin.close();assert e.wait()==0;os.rename(t,f'out/{n}.mp4');print(n,round(D,1),flush=True)
    b.close()
