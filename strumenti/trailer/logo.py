import base64
from playwright.sync_api import sync_playwright
src=open('/home/claude/proj/copertina-itch.py').read().split('\n'); ns={'json':__import__('json'),'math':__import__('math')}
for l in src:
    if l.startswith(('TR=','B0=','PB=','corpo=','logo=')): exec(l,ns)
F=base64.b64encode(open('/home/claude/karmapolis0.48/caratteri/fredoka.woff2','rb').read()).decode()
h=f'''<style>@font-face{{font-family:F;src:url(data:font/woff2;base64,{F});font-weight:300 700}}*{{margin:0}}html,body{{background:transparent}}text{{font-family:F;font-weight:700;paint-order:stroke;stroke:#2a2233}}</style><svg xmlns="http://www.w3.org/2000/svg" width="2016" height="480" viewBox="50 -5 504 120">{ns['logo']}</svg>'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); g=b.new_page(viewport={'width':2016,'height':480}); g.set_content(h); g.wait_for_timeout(400); g.locator('svg').screenshot(path='scritte/logo.png',omit_background=True); b.close()
