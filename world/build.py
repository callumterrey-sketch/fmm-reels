import subprocess,base64,re,os,shutil,zipfile
os.chdir('/home/claude/world')
open('world.own.js','w').write(open('world.js').read().replace("'./live.js'","'./own.js'"))
subprocess.run(['npx','esbuild','world.own.js','--bundle','--minify','--target=es2022','--outfile=own.bundle.js','--log-level=error','--format=esm'],check=True)
js=open('own.bundle.js').read().replace('</script','<\\/script')
h=open('index.html').read()
h=re.sub(r'<link href="https://fonts[^>]*>\n','',h);h=re.sub(r'<meta name="claude:search"[^>]*>','',h)
h=h.replace('<style>','<style>@font-face{font-family:Archivo;font-weight:100 900;font-stretch:62% 125%;src:url(data:font/woff2;base64,'+base64.b64encode(open('archivo.woff2','rb').read()).decode()+')}\n',1)
i=h.index('<script type="importmap">');j=h.index('</body>');h=h[:i]+'<script type="module">'+js+'</script>'+h[j:]
h=h.replace('<title>One Person Wealth in 3D</title>','<title>Your business island</title>').replace('>One Person Wealth</h1>','>Your business island</h1>')
os.makedirs('product',exist_ok=True);open('product/Your Business Island.html','w').write(h);print(len(h)//1024,'KB')
