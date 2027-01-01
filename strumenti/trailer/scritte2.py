import base64,json
from playwright.sync_api import sync_playwright
F=base64.b64encode(open('/home/claude/karmapolis0.48/caratteri/fredoka.woff2','rb').read()).decode()
S='''<style>@font-face{font-family:F;src:url(data:font/woff2;base64,%s);font-weight:300 700}*{margin:0;box-sizing:border-box}html,body{background:transparent}body{width:1080px;display:inline-block;font-family:F,'Noto Color Emoji';text-align:center;padding:40px 30px}
.g{font-weight:700;font-size:112px;line-height:1.0;color:#fff;paint-order:stroke;-webkit-text-stroke:22px #2a2233;text-transform:uppercase;letter-spacing:-1px;filter:drop-shadow(0 8px 0 rgba(42,34,51,.55))}.g b{color:#ffd84d}.g i{font-style:normal;color:#ff6b5c}
.p{font-weight:600;font-size:58px;line-height:1.15;color:#fff;paint-order:stroke;-webkit-text-stroke:14px #2a2233;margin-top:14px}
.c{font-weight:500;font-size:66px;line-height:1.22;color:#f4f1ee;text-shadow:0 3px 22px rgba(0,0,0,.95),0 0 8px rgba(0,0,0,.8);letter-spacing:.5px}.c b{font-weight:700;letter-spacing:10px;font-size:88px}
.n{display:inline-block;background:#ffd84d;border:9px solid #2a2233;box-shadow:14px 14px 0 #2a2233;transform:rotate(-3deg);padding:6px 46px 14px;font-weight:700;font-size:170px;line-height:1;color:#2a2233;text-transform:uppercase}.nn{display:inline-block;background:#fffaf0;border:7px solid #2a2233;box-shadow:9px 9px 0 #2a2233;transform:rotate(-3deg) translate(34px,14px);padding:10px 30px 14px;font-weight:600;font-size:54px;color:#2a2233}
.k{display:inline-block;background:#ffd84d;color:#2a2233;border:8px solid #2a2233;border-radius:90px;box-shadow:9px 9px 0 #2a2233;padding:16px 50px 20px;font-weight:700;font-size:68px;margin-top:26px}</style>'''%F
def g(a,b=''): return '<div class=t>'+a+('</div><div class=u>'+b+'</div>' if b else '</div>')
T={
'a1':'<div class=c><b>MILANOPOLIS</b><br>Una città che ha perso i colori.</div>','a2':'<div class=c>Rabbia. Solitudine. Ansia.</div>','a3':'<div class=c>Serviva qualcuno di <b style="letter-spacing:1px;font-size:72px">serio</b>.</div>','a4':g('Abbiamo trovato loro.'),
'v1':g('Non è uno sparatutto.','È un curatutto.'),
'cura':g('Cura le persone.'),'gcura':g('Si gioca così.','Ti avvicini, capisci cos’ha, scegli la cura.'),'libera':g('Ridai colore alla città.'),'squadra':g('Da solo o in squadra.'),'gfoc':g('Ogni quartiere ha il suo problema.','Spegnetelo insieme.'),
'gmappa':g('Scegli dove servi.'),'taxi':g('In taxi.'),'tram':g('In tram, che inquina meno.'),'amici':g('O con gli amici in auto.'),'gauto':g('La città è tutta tua.'),
'leo':'<div class=n>Leo</div><br><div class=nn>Rovina tutto. Per lavoro.</div>','carlo':'<div class=n>Carlo</div><br><div class=nn>Lo ferma. In monopattino.</div>','antony':'<div class=n>Antony</div><br><div class=nn>Vende proteine. Funzionano.</div>',
'auto':g('Guida con prudenza.'),'auto2':g('…come non detto.'),'pol':g('Scusi, agente.'),'pol2':g('Era un’emergenza emotiva.'),
'f1':'<div class=c>È una beta. L’ho fatta io.</div>','f2':'<div class=c>Qualcosa si romperà.</div>','f3':g('Crescerà insieme a voi.'),'f4':g('Se mi supporterete.'),'f5':g('E soprattutto, sopporterete.'),
'v2':'<div class=w>Work in progress</div>','cta':'<div class=k>Gratis, dal browser</div><br><div class=t style="margin-top:34px;font-size:92px">Link in bio</div>','ctay':'<div class=k>Gratis, dal browser</div><br><div class=t style="margin-top:34px;font-size:84px">Link in descrizione</div>','fine':'<div class=u style="font-size:46px">Lo sto ancora sistemando. Il gioco, dico.</div>'}
S=S.replace('</style>','.t{font-weight:600;font-size:80px;line-height:1.12;color:#fff;letter-spacing:.2px;text-shadow:0 4px 26px rgba(0,0,0,.85),0 2px 5px rgba(0,0,0,.75)}.u{font-weight:500;font-size:54px;line-height:1.25;color:#fff;margin-top:12px;text-shadow:0 3px 20px rgba(0,0,0,.9),0 2px 4px rgba(0,0,0,.8)}.w{font-weight:500;font-size:40px;letter-spacing:9px;text-transform:uppercase;color:#fff;text-shadow:0 2px 12px rgba(0,0,0,.85)}</style>')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); g=b.new_page(viewport={'width':1080,'height':900})
    for k,h in T.items(): g.set_content(S+h); g.evaluate("document.fonts.ready"); g.wait_for_timeout(120); g.locator('body').screenshot(path=f'scritte2/{k}.png',omit_background=True)
    b.close()
