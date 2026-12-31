"""Dashboard reels. python3 dash.py look|render NAME...  specs in dash/NAME.json"""
import json,sys,os,subprocess,glob,wave,numpy as np
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));os.chdir(H);os.makedirs('out',exist_ok=True)
EX=(glob.glob('/opt/pw-browsers/chromium*/chrome-linux*/chrome')+[None])[0];D=13.0;C=dict(x=1160,y=0,width=1080,height=1920);sr=44100
def sound(s,out,seed):
    N=int(sr*D);o=np.zeros(N+sr*3);g=np.random.default_rng(seed);q=lambda l:np.arange(int(l*sr))/sr;mf=lambda m:440*2**((m-69)/12)
    def put(x,a,v): i=int(max(0,a)*sr);x=x[:len(o)-i];o[i:i+len(x)]+=x*v
    P=[[45,57,60,64],[41,53,57,60],[48,55,60,64],[43,55,59,62]] if seed%2 else [[42,54,57,61],[38,50,54,57],[45,52,57,61],[40,52,56,59]]
    bt=.52
    for b in range(int(D/bt)+1):
        c=P[(b//4)%4];t=b*bt
        if b%4==0:
            x=q(2.5)
            for m in c[1:]: put((np.sin(2*np.pi*mf(m)*x)+.35*np.sin(2*np.pi*mf(m)*1.004*x))*np.minimum(1,x*3)*np.exp(-x*.7),t,.085)
        if t>=3.1 or b==0:
            x=q(.4);put(np.sin(2*np.pi*np.cumsum(44+110*np.exp(-x*32))/sr)*np.exp(-x*9),t,.55)
            if b%2: x=q(.12);put(np.diff(g.normal(size=len(x)),prepend=0)*np.exp(-x*30),t,.11)
        x=q(.5);put(np.sin(2*np.pi*mf(c[0]-12)*x)*np.exp(-x*3)*np.minimum(1,x*200),t,.26)
        for k in (0,1): x=q(.4);put(np.sin(2*np.pi*mf(c[1+(b+k)%3]+12)*x)*np.exp(-x*8),t+k*bt/2,.05)
    for k in range(34): x=q(.02);put(np.diff(g.normal(size=len(x)),prepend=0)*np.exp(-x*230),.25+k*.066+g.uniform(0,.02),.36)
    for a in (2.75,9.9): x=q(.7);put(np.diff(g.normal(size=len(x)),prepend=0)*np.sin(np.pi*x/.7)**2,a,.16)
    n=len(s['cards'])
    for i in range(n): x=q(.35);put(np.sin(2*np.pi*mf(76+[0,3,5,7,10,12][i%6])*x)*np.exp(-x*13),3.45+i*3/n,.12)
    x=q(.05);put(np.sin(2*np.pi*1500*x)*np.exp(-x*120),7.92,.4)
    for j in range(max([len(c.get('rows',[])) for c in s['cards']])): x=q(.4);put(np.sin(2*np.pi*mf(81+2*j)*x)*np.exp(-x*9),8.75+j*.22,.12)
    o=np.tanh(o[:N]*1.2);o*=.82/abs(o).max();o[-int(.4*sr):]*=np.linspace(1,0,int(.4*sr))
    w=wave.open(out,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((o*32767).astype('<i2').tobytes())
mode,names=sys.argv[1],sys.argv[2:]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=EX,args=['--allow-file-access-from-files']);g=b.new_page(viewport={'width':3400,'height':1920});g.on('pageerror',lambda e:print('ERR',e));g.goto('file://'+H+'/dash.html');g.evaluate('document.fonts.load("800 50px A")')
    for i,n in enumerate(names):
        s=json.load(open(f'dash/{n}.json'));g.evaluate('s=>load(s)',s)
        if mode=='look':
            fs=[]
            for t in (0,2.3,4.2,6,7.95,9.6,12.5): g.evaluate('t=>go(t)',t);f=f'/tmp/d{len(fs)}.png';g.screenshot(path=f,clip=C);fs.append(f)
            subprocess.run(['montage',*fs,'-resize','330x','-tile','7x1','-geometry','+5+0',f'out/{n}.jpg'],check=True);continue
        sound(s,f'/tmp/{n}.wav',s.get('seed',i));t=f'out/{n}.tmp.mp4'
        e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-i',f'/tmp/{n}.wav','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',t],stdin=subprocess.PIPE)
        for k in range(int(D*30)): g.evaluate('t=>go(t)',k/30);e.stdin.write(g.screenshot(type='jpeg',quality=92,clip=C))
        e.stdin.close();assert e.wait()==0;os.rename(t,f'out/{n}.mp4');print(n,flush=True)
    b.close()
