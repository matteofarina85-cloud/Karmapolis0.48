// finto Wix per le prove: niente rete vera
import http from 'node:http'; const C={}; let n=0;
http.createServer((q,r)=>{ let b=''; q.on('data',x=>b+=x); q.on('end',()=>{ const J=(o,s=200)=>{ r.writeHead(s,{'Content-Type':'application/json'}); r.end(JSON.stringify(o)); }, d=b?JSON.parse(b):{}, u=new URL(q.url,'http://x');
  if(u.pathname==='/oauth2/token'){ if(d.grantType==='anonymous') return J({access_token:'visita'}); const c=C[d.code]; if(!c) return J({err:1},400); delete C[d.code]; return J({access_token:'membro-'+c.chi}); }
  if(u.pathname.endsWith('/redirect-session')){ const a=d.auth.authRequest; return J({redirectSession:{fullUrl:`http://127.0.0.1:8790/login?r=${encodeURIComponent(a.redirectUri)}&s=${a.state}&idp=${a.idp||''}`}}); }
  if(u.pathname==='/login'){ const c='cod'+(++n); C[c]={chi:process.env.CHI||'teo'}; r.writeHead(302,{Location:u.searchParams.get('r')+'#code='+c+'&state='+u.searchParams.get('s')}); return r.end(); }
  if(u.pathname.endsWith('/members/my')) return J({member:{id:q.headers.authorization}}); J({},404); }); }).listen(8790,'127.0.0.1');
