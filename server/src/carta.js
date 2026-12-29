/* 🪪 La carta d'identità di Karmapolis (29/12/2026, chiesta da Teo: login del blog veloce e simpatico).
   Il gioco apre /entra in una finestra → qui si prepara la richiesta e si va da Google o dalla pagina di accesso del blog (Wix) → si torna su /torno →
   il server scambia il codice con Wix, legge SOLO l'identificativo dell'iscritto e dà al gioco un timbro suo (un segreto lungo e casuale).
   Password, email e chiavi di Wix non arrivano mai al gioco e non vengono salvate. Ogni iscritto ha il suo cassetto (Cittadino) col salvataggio. */
import { DurableObject } from 'cloudflare:workers';

const CLIENTE = 'c75ffd96-eb8b-4328-94a3-7da3608ff855'; // numero pubblico del collegamento «Karmapolis» nel sito: non è un segreto
const GOOGLE = '0e6a50f5-b523-4e29-990d-f37fa2ffdd69';   // l'accesso con Google secondo la documentazione di Wix
const GIOCHI = env => ({ web: 'https://matteofarina85-cloud.github.io/Karmapolis0.48/', ...(env.PROVA ? { dev: 'http://localhost:8765/' } : {}) });
const PESO = 60000, GIORNO = 24 * 3600 * 1000, SESSIONI = 12, MAX = 8;
/* 🔏 le due caselle del gioco (iscrizione al blog e informativa privacy): senza non si entra, e nel cassetto resta scritto quale testo e quando */
const CLAUSOLE = '2026-12-29b';

const b64 = b => btoa(String.fromCharCode(...new Uint8Array(b))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
const caso = n => b64(crypto.getRandomValues(new Uint8Array(n)));
const impronta = async t => b64(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t)));
const wix = (env, p, o) => fetch((env.WIX || 'https://www.wixapis.com') + p, { ...o, signal: AbortSignal.timeout(12000) });

const SIC = { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store', 'Referrer-Policy': 'no-referrer', 'X-Content-Type-Options': 'nosniff', 'X-Frame-Options': 'DENY' };
const pagina = (titolo, testo, script = '') => `<!doctype html><html lang="it"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Karmapolis</title><style>body{margin:0;min-height:100vh;display:grid;place-items:center;background:#2a2147;font:600 17px/1.4 system-ui,sans-serif;color:#2a2233;text-align:center}main{background:#fffaf0;border:4px solid #2a2233;border-radius:24px;box-shadow:0 6px 0 #17131f;padding:26px 24px;max-width:320px}b{display:block;font-size:24px;margin-bottom:6px}i{display:block;font-style:normal;font-size:46px;animation:t 1s ease-in-out infinite alternate}@keyframes t{to{transform:rotate(-12deg) scale(1.12)}}a{color:#c2402a}</style><main><i>🪪</i><b id="t">${titolo}</b><span id="s">${testo}</span></main>${script}</html>`;
const scusa = (env, t, s = 400) => new Response(pagina('Ops!', `${t}<br><br><a href="${GIOCHI(env).web}">Torna a Karmapolis</a>`), { status: s, headers: SIC });

export async function carta(req, env, u, H, okOrigine) {
  const cassa = c => env.CASSA.get(env.CASSA.idFromName(c), { locationHint: 'weur' });
  if (u.pathname === '/entra' && req.method === 'GET') {
    const g = u.searchParams.get('g') || 'web', email = u.searchParams.get('p') === 'email'; if (!Object.hasOwn(GIOCHI(env), g)) return scusa(env, 'Il gioco non è quello giusto.');
    if (u.searchParams.get('ok') !== CLAUSOLE) return scusa(env, 'Prima di entrare bisogna spuntare le due caselle (iscrizione al blog e privacy). Ricarica il gioco e riprova.');
    try {
      const st = caso(24), ver = caso(48), ch = await impronta(ver), J = { 'Content-Type': 'application/json' };
      const v = await (await wix(env, '/oauth2/token', { method: 'POST', headers: J, body: JSON.stringify({ clientId: CLIENTE, grantType: 'anonymous' }) })).json();
      const q = await wix(env, '/_api/redirects-api/v1/redirect-session', { method: 'POST', headers: { ...J, authorization: v.access_token }, body: JSON.stringify({ auth: { authRequest: { redirectUri: u.origin + '/torno', clientId: CLIENTE, codeChallenge: ch, codeChallengeMethod: 'S256', responseMode: 'fragment', responseType: 'code', scope: 'offline_access', state: st, ...(email ? {} : { idp: GOOGLE }) } }, preferences: { additionalQueryParameters: { lang: 'it' } } }) });
      const url = (await q.json())?.redirectSession?.fullUrl; if (!url || !/^https?:\/\//.test(url)) { console.log('wix entra', q.status); return scusa(env, 'Il blog non risponde. Riprova tra poco.', 502); }
      await cassa('st:' + st).metti(JSON.stringify({ ver, g, ok: Date.now() }), 15 * 60000);
      return new Response(null, { status: 302, headers: { Location: url, 'Cache-Control': 'no-store', 'Referrer-Policy': 'no-referrer', 'Set-Cookie': `kst=${st}; Path=/torno; Max-Age=900; HttpOnly; Secure; SameSite=Lax` } });
    } catch (e) { console.log('entra', String(e)); return scusa(env, 'Non riesco a collegarmi al blog. Riprova tra poco.', 502); }
  }
  if (u.pathname === '/torno' && req.method === 'GET') {
    const n = caso(12); return new Response(pagina('Timbro la carta…', 'Un attimo solo.', `<script nonce="${n}">(async()=>{const h=new URLSearchParams(location.hash.slice(1));history.replaceState(null,'','/torno');const ko=t=>{document.getElementById('t').textContent='Ops!';document.getElementById('s').textContent=t+' Chiudi questa finestra e riprova dal gioco.'};if(!h.get('code'))return ko(h.get('error')==='access_denied'?'Hai annullato.':'L\\'accesso non è riuscito.');try{const q=await fetch('/torno',{method:'POST',body:JSON.stringify({code:h.get('code'),state:h.get('state')})}),d=await q.json();if(d.url)location.replace(d.url);else ko(d.err||'L\\'accesso non è riuscito.')}catch(e){ko('La rete non risponde.')}})()</script>`), { headers: { ...SIC, 'Content-Security-Policy': `default-src 'none'; style-src 'unsafe-inline'; script-src 'nonce-${n}'; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'` } });
  }
  if (u.pathname === '/torno' && req.method === 'POST') {
    const no = (err, s = 400) => Response.json({ err }, { status: s, headers: { 'Cache-Control': 'no-store' } }); if (req.headers.get('Origin') !== u.origin) return no('Non valido.', 403);
    let d; try { d = JSON.parse((await req.text()).slice(0, 6000)); } catch { return no('Non valido.'); }
    const st = String(d?.state || ''), ck = /(?:^|;\s*)kst=([\w-]+)/.exec(req.headers.get('Cookie') || '')?.[1]; if (!/^[\w-]{20,64}$/.test(st) || st !== ck) return no('È passato troppo tempo.');
    const s = await cassa('st:' + st).prendi(); if (!s) return no('È passato troppo tempo.'); const { ver, g, ok } = JSON.parse(s); if (!ok) return no('Prima spunta le due caselle nel gioco.');
    try {
      const t = await wix(env, '/oauth2/token', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ clientId: CLIENTE, grantType: 'authorization_code', redirectUri: u.origin + '/torno', code: String(d.code), codeVerifier: ver }) }), tk = (await t.json()).access_token; if (!tk) { console.log('wix token', t.status); return no('Il blog non ha confermato.', 502); }
      const m = await wix(env, '/members/v1/members/my', { headers: { authorization: tk } }), id = (await m.json())?.member?.id; if (!id) { console.log('wix iscritto', m.status); return no('Non trovo il tuo profilo sul blog.', 502); }
      const casa = env.CITTADINO.idFromName('wix:' + id), segreto = await env.CITTADINO.get(casa, { locationHint: 'weur' }).entra({ testo: CLAUSOLE, quando: ok });
      return Response.json({ url: GIOCHI(env)[g] + 'carta.html#' + casa.toString() + '.' + segreto }, { headers: { 'Cache-Control': 'no-store', 'Set-Cookie': 'kst=; Path=/torno; Max-Age=0; HttpOnly; Secure; SameSite=Lax' } });
    } catch (e) { console.log('torno', String(e)); return no('Il blog non risponde.', 502); }
  }
  if (u.pathname === '/carta' && req.method === 'POST') {
    const R = (d, status = 200) => Response.json(d, { status, headers: H }); if (!okOrigine(req.headers.get('Origin'))) return R({ err: 'origine' }, 403);
    const t = await req.text(); if (t.length > PESO + 500) return R({ err: 'troppo grande' }, 413); let d; try { d = JSON.parse(t); } catch { return R({ err: 'non valido' }, 400); }
    const m = /^([0-9a-f]{64})\.([\w-]{43})$/.exec(String(d?.t || '')); if (!m || !['io', 'salva', 'esci', 'togli', 'cancella'].includes(d.f)) return R({ err: 'carta' }, 401);
    let casa; try { casa = env.CITTADINO.get(env.CITTADINO.idFromString(m[1])); } catch { return R({ err: 'carta' }, 401); }
    if (d.f === 'salva' && (typeof d.dati !== 'object' || !d.dati)) return R({ err: 'non valido' }, 400);
    const q = await casa.fai(d.f, m[2], { n: /^(nuova|\d{1,6})$/.test(String(d.n || '')) ? String(d.n) : '', dati: d.dati, base: d.base | 0, disp: String(d.disp || '').slice(0, 40) }); return R(q, q.err === 'carta' ? 401 : 200);
  }
  return null;
}

/* quello che serve per disegnare le carte: nome, livello e faccia */
const elenco = C => [...C].map(([n, v]) => { let d = {}, lv = 1, look = 0; try { d = JSON.parse(v.dati); lv = JSON.parse(d.prog || '{}').lv | 0 || 1; look = JSON.parse(d.casa || '{}').look | 0; } catch { } return { n, quando: v.quando, nome: String(d.name || '').slice(0, 24), lv, look, avatar: String(d.avatar || '').slice(0, 200) }; });

/* il cassetto di un iscritto */
export class Cittadino extends DurableObject {
  async entra(clau) { await this.ctx.storage.put('clau', clau); const s = caso(32), S = (await this.ctx.storage.get('sess')) || []; S.push({ h: await impronta(s), q: Date.now() }); S.sort((a, b) => b.q - a.q); await this.ctx.storage.put('sess', S.slice(0, SESSIONI)); return s; }
  async fai(f, segreto, d) {
    const M = this.ctx.storage, S = (await M.get('sess')) || [], h = await impronta(segreto), io = S.find(x => x.h === h), ora = Date.now(); if (!io) return { err: 'carta' };
    if (ora - io.q > GIORNO) { io.q = ora; await M.put('sess', S); }
    if (f === 'esci') { await M.put('sess', S.filter(x => x.h !== h)); return { ok: 1 }; }
    if (f === 'cancella') { await M.deleteAlarm(); await M.deleteAll(); return { ok: 1 }; }
    if ((await M.get('clau'))?.testo !== CLAUSOLE) return { err: 'carta' }; /* chi era entrato prima delle caselle rientra e le spunta: le carte restano */
    /* 🪪 29/12 Teo: «uno può avere più carte, così nessuno perde niente». Ogni personaggio è una carta c:NUMERO; il primo salvataggio (e quello tenuto da parte) della versione prima diventano carte anche loro */
    const v0 = await M.get('salva'); if (v0) { const vec = await M.get('vecchio'); await M.put('c:1', v0); if (vec && vec.dati !== v0.dati) await M.put('c:2', { dati: vec.dati, ver: 1, quando: v0.quando, disp: '' }); await M.put('ult', 2); await M.delete(['salva', 'vecchio']); await M.deleteAlarm(); }
    const C = new Map([...(await M.list({ prefix: 'c:' }))].map(([k, v]) => [k.slice(2), v]).sort((a, b) => a[0] - b[0])), n = d.n || C.keys().next().value || 'nuova', v = C.get(n);
    if (f === 'togli') { if (!d.n || !v) return { err: 'sparita' }; await M.delete('c:' + n); C.delete(n); return { ok: 1, carte: elenco(C) }; }
    if (f === 'io') return v ? { n, ver: v.ver, quando: v.quando, disp: v.disp, dati: JSON.parse(v.dati), carte: elenco(C) } : { n, ver: 0, dati: null, carte: elenco(C) };
    const dati = JSON.stringify(d.dati);
    if (n === 'nuova') { for (const [k, x] of C) if (x.dati === dati) return { n: k, ver: x.ver, quando: x.quando, carte: elenco(C) }; if (C.size >= MAX) return { err: 'piene', carte: elenco(C) }; const k = String(((await M.get('ult')) || 0) + 1), x = { dati, ver: 1, quando: ora, disp: d.disp }; await M.put('ult', +k); await M.put('c:' + k, x); C.set(k, x); return { n: k, ver: 1, quando: ora, carte: elenco(C) }; }
    if (!v) return { err: 'sparita' }; if (d.base !== v.ver) return { conflitto: 1, n, ver: v.ver, quando: v.quando, disp: v.disp, dati: JSON.parse(v.dati) };
    const x = { dati, ver: v.ver + 1, quando: ora, disp: d.disp }; await M.put('c:' + n, x); return { n, ver: x.ver, quando: ora };
  }
}
