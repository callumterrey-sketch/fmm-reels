"""Carousels, 1080x1350, same look as pop.html. python3 car.py [NAME...]; slides in car/decks.json"""
import json,sys,os,re,glob,subprocess
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));os.chdir(H)
EX=(glob.glob('/opt/pw-browsers/chromium*/chrome-linux*/chrome')+[None])[0]
css=re.search(r'<style>(.*?)</style>',open('pop.html').read(),re.S)[1]
b=lambda s:re.sub(r'\*([^*]+)\*',r'<b>\1</b>',s)
extra='''body{height:1350px}#bg{inset:auto;top:0;height:1350px;width:%dpx;left:%dpx;background:none}#bg i{position:absolute;width:1700px;height:1500px;top:-60px;background:radial-gradient(closest-side,#7a4300,#2a160499 58%%,#0000)}
.s{position:absolute;inset:0;padding:66px 70px 120px;display:flex;flex-direction:column;overflow:hidden}
.hd{font-weight:860;letter-spacing:-.04em;line-height:.98;font-size:112px;text-wrap:balance;text-shadow:0 6px 40px #000a}.hd b,.sub b,.ex b{color:#ffb000;font-weight:inherit}.sub{font-size:52px;font-weight:600;line-height:1.2;letter-spacing:-.02em;color:#ecdcc4;margin-top:30px;text-wrap:pretty}
.ft{position:absolute;left:70px;right:70px;bottom:44px;display:flex;justify-content:space-between;align-items:center;font-size:34px;font-weight:700;letter-spacing:-.01em;color:#cdb48e}.ft span:last-child{color:#ffb000}
.pp{position:relative;left:0;width:940px;padding:38px 48px 56px;margin-top:34px;flex:none}.pp .l{padding:11px 0}.pp h3{margin-bottom:14px}.pp hr{margin:10px 0}.pp .t{padding-top:12px}
.nts{display:flex;flex-direction:column;gap:14px;margin-top:30px}.nt{position:relative;left:0;right:0;font-size:54px;padding-top:24px;padding-bottom:24px}.nt.big{font-size:104px;line-height:1.02;font-weight:800;padding:200px 50px 60px;letter-spacing:-.04em;border-radius:64px}.nt.big small{position:absolute;left:176px;top:66px;font-size:42px}.nt.big u,.nt.big img{left:50px;top:46px;width:100px;height:100px}
#bd{position:relative;left:0;right:0;top:0;height:auto;margin-top:34px;padding:24px 26px 20px}#bd h4{padding-bottom:14px}#bd .f{padding-top:10px}.rw{height:84px;margin-bottom:8px}.rw>div{font-size:52px}
.tm{font-size:150px;font-weight:880;letter-spacing:-.06em;line-height:.9;color:#ffb000;margin-bottom:22px}.ex{font-family:M;font-weight:700;font-size:62px;letter-spacing:-.05em;background:#fffaf0;color:#1b1712;display:flex;justify-content:space-between;padding:26px 36px;margin-bottom:44px;transform:rotate(-1.2deg);box-shadow:0 20px 60px #000a}.ex s{text-decoration-thickness:7px;text-decoration-color:#d3200f}
.pr{margin-top:auto;margin-bottom:20px;background:#fff8ea;color:#1a120a;border-radius:52px;padding:44px 48px 48px;font-size:74px;line-height:1.12;font-weight:660;letter-spacing:-.028em;box-shadow:0 30px 100px #000c;text-wrap:pretty}.pr small{display:flex;align-items:center;gap:18px;font-size:36px;font-weight:720;color:#8a5a00;margin-bottom:22px;letter-spacing:-.01em}.pr img{width:58px;height:58px;border-radius:17px}
.md{margin:auto 0}.pl{display:inline-block;background:#ffb000;color:#180e01;font-size:62px;font-weight:840;letter-spacing:-.035em;border-radius:36px;padding:28px 44px;margin-top:54px}'''
def obj(x):
    k=x['k'];hd=f'<div class="hd" style="font-size:{x.get("z",112)}px">{b(x["t"])}</div>' if 't' in x else ''
    sub=f'<div class="sub">{b(x["p"])}</div>' if 'p' in x else ''
    ln=lambda l:'<hr>' if l=='-' else f'<div class="l {l[2] if len(l)>2 else ""}"><span>{l[0]}</span><span>{l[1]}</span></div>'
    nt=lambda n,c='':f'<div class="nt {n[1]} {c}">'+(f'<u style="background:{n[4]}">{n[3]}</u>' if len(n)>3 else '<img src="img/avatar.jpg">')+f'<small>{n[2]}</small>{b(n[0])}</div>'
    if k=='receipt': return hd+f'<div class="pp {x.get("c","")}"><h2>{x["h"]}</h2><h3>{x["s"]}</h3>{"".join(map(ln,x["l"]))}</div>'
    if k=='phone': return hd+'<div class="nts">'+''.join(map(nt,x['n']))+'</div>'
    if k=='text': return '<div class="md">'+nt(x['n'],'big')+sub+'</div>'
    if k=='board': return hd+f'<div id="bd"><h4>{x["h"]}</h4>'+''.join(f'<div class="rw"><div class="d">{r[0]}</div><div class="{r[2] if len(r)>2 else ""}">{r[1]}</div></div>' for r in x['l'])+f'<div class="f">{b(x["f"])}</div></div>'
    if k=='prompt': return (f'<div class="tm">{x["n"]}</div>' if 'n' in x else '')+(f'<div class="ex"><s>{x["x"][0]}</s><span>{x["x"][1]}</span></div>' if 'x' in x else '')+hd+sub+f'<div class="pr"><small><img src="img/avatar.jpg">Paste this into your AI</small>{x["q"]}</div>'
    return f'<div class="md">{hd}{sub}'+(f'<div class="pl">{x["b"]}</div>' if 'b' in x else '')+'</div>'
D=json.load(open('car/decks.json'));names=sys.argv[1:] or list(D)
with sync_playwright() as p:
    br=p.chromium.launch(executable_path=EX,args=['--allow-file-access-from-files']);g=br.new_page(viewport={'width':1080,'height':1350})
    for n in names:
        fs=[];N=len(D[n]);os.makedirs(f'../carousels/{n}',exist_ok=True)
        for i,x in enumerate(D[n]):
            gl=''.join(f'<i style="left:{j*1080-850+(j%2)*200}px"></i>' for j in range(0,N+1))
            r='Swipe →' if i==0 else ('Save this' if i==N-1 else f'{i+1} of {N}')
            open('_c.html','w').write(f'<!DOCTYPE html><meta charset=utf-8><style>{css}{extra%(N*1080,-i*1080)}</style><body><div id=bg>{gl}</div><div class=s>{obj(x)}</div><div class=ft><span>One Person Wealth</span><span>{r}</span></div>')
            g.goto('file://'+H+'/_c.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(120)
            o=g.evaluate('''()=>{const f=document.querySelector('.ft').getBoundingClientRect().top,r=[];document.querySelectorAll('.s *').forEach(e=>{const q=e.getBoundingClientRect();if(q.bottom>f+2||q.right>1082||e.scrollWidth>e.clientWidth+3&&e.clientWidth)r.push(e.className+':'+Math.round(q.bottom)+','+Math.round(q.right))});const k=[...document.querySelector('.s').children];k.forEach((e,i)=>{if(i&&e.getBoundingClientRect().top<k[i-1].getBoundingClientRect().bottom+14)r.push('overlap '+e.className)});return r}''')
            if o: print(n,i+1,o[:4])
            f=f'../carousels/{n}/{i+1}.jpg';g.screenshot(path=f,type='jpeg',quality=94);fs.append(f)
        subprocess.run(['montage',*fs,'-resize','420x','-tile','4x','-geometry','+8+8','-background','#222',f'out/car-{n}.jpg'],check=True)
    br.close()
os.remove('_c.html')
