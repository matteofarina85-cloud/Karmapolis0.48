/* crea en.html da index.html. Uso: node costruisci.cjs [cartella del gioco] */
const {fs,pezzi,script,blocchi}=require('./lib.cjs'); const DIR=process.argv[2]||require('path').resolve(__dirname,'../..'), OUT=process.argv[3]||DIR+'/en.html'; let H=fs.readFileSync(DIR+'/index.html','utf8'); const D=JSON.parse(fs.readFileSync(__dirname+'/en.json')), C=JSON.parse(fs.readFileSync(__dirname+'/en/9-corti.json'));
const NU=JSON.parse(fs.readFileSync(__dirname+'/en/nuove.json')); const P=require('./punti.cjs'); let err=0; for(const [a,b,n] of P.prima){ const k=H.split(a).length-1; if(k!==(n||1)){ console.log('PUNTO',k,JSON.stringify(a).slice(0,140)); err++; continue; } H=H.split(a).join(b); }
{ const N=H.split('\n'); for(const [a,b] of P.righe){ const L=N.map((l,i)=>l.startsWith(a)?i:-1).filter(i=>i>=0); if(L.length!==1){ console.log('RIGA',L.length,a); err++; continue; } N[L[0]]=b; } H=N.join('\n'); }
/* novità */ { const i=H.indexOf('var NEWS=['), j=H.indexOf('\n];',i); H=H.slice(0,i)+'/*EN*/var NEWS='+fs.readFileSync(__dirname+'/novita-en.js','utf8').trim()+H.slice(j+2); }
const n0=H.indexOf('/*EN*/var NEWS='), n1=H.indexOf('];',H.indexOf('function fill',n0)-400);
const ac=require('acorn'), manca=new Map(); const IT=/[àèéìòù]|\b(l|all|dell|dall|nell|un|c)'[aeiouh]|\b(il|lo|la|gli|le|di|del|dei|della|che|per|con|una|sono|non|più|nel|alla|alle|dal|hai|sei|tuo|tua|qui|poi|anche|ora|chi|si|ti|vai|premi|tocca)\b/i;
const f=u=>{ const m=u.replace(/<[^>]*>/g,''); if(!/[a-zàèéìòù]{2,}/i.test(m)) return u; if(u in D) return D[u]; if(IT.test(m)&&!/\b(vec[234]|float|uniform|gl_)/.test(u)&&!P.noti.has(u)) manca.set(u,1); return u; };
const Q=v=>"'"+v.replace(/\\/g,'\\\\').replace(/'/g,"\\'").replace(/\n/g,'\\n').replace(/\r/g,'\\r').replace(/\u2028/g,'\\u2028')+"'"; const V=new Set(['AV','UM_NAMES','EDTAG','EDCOP','QHAIR_ED','VZONE','VNUM','NUMW','VBOT','VALL','AVEN']);
let R=[]; const B=blocchi(H), w=require('acorn-walk'); let k=0;
for(const [a,b] of B){ const S=H.slice(a,b), A=ac.parse(S,{ecmaVersion:2023,sourceType:'module',allowAwaitOutsideFunction:true}); const salta=[]; w.simple(A,{VariableDeclarator(n){ if(V.has(n.id.name)) salta.push([n.start,n.end]); },AssignmentExpression(n){ if(n.left.type==='MemberExpression'&&n.left.object.name==='AV') salta.push([n.start,n.end]); }});
  script(S,(n,v,cor)=>{ const p=a+n.start; if(p>=n0&&p<=n1) return; if(salta.some(([x,y])=>n.start>=x&&n.end<=y)) return; if(cor){ if(v in NU){ R.push([p,a+n.end,Q(NU[v])]); k++; } return; } const t=pezzi(v,f); if(t!==v){ R.push([p,a+n.end,Q(t)]); k++; } }); }
/* html fisso */ { let pos=H.indexOf('<body'); const fuori=[]; for(const m of H.matchAll(/<(script|style)[\s\S]*?<\/\1>|<!--[\s\S]*?-->/g)){ if(m.index<pos) continue; fuori.push([pos,m.index]); pos=m.index+m[0].length; } fuori.push([pos,H.length]); for(const [a,b] of fuori){ const s=H.slice(a,b), t=pezzi(s,u=>f(u.trim()===u?u:u)); if(t!==s) R.push([a,b,t]); } }
R.sort((a,b)=>b[0]-a[0]); for(const [a,b,t] of R) H=H.slice(0,a)+t+H.slice(b);
H=H.replace('const AVEN=null','const AVEN='+JSON.stringify({...C,...Object.fromEntries(Object.entries(D).filter(([k])=>k.length<34&&!/[<🔒]/u.test(k)))}));
fs.writeFileSync(OUT,H); console.log('sostituiti',k,'mancano',manca.size,'punti sbagliati',err); fs.writeFileSync(__dirname+'/mancano.txt',[...manca.keys()].join('\n'));
if(err) process.exit(1);
