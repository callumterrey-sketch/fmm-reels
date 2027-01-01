import base64,subprocess
subprocess.run('convert ../s6.png -resize 1760x -quality 80 bg.jpg',shell=True,check=True)
b=lambda f:base64.b64encode(open(f,'rb').read()).decode()
open('Clock Off 2027.html','w').write(open('src.html').read().replace('@@F@@',b('archivo.woff2')).replace('@@BG@@',b('bg.jpg')))
