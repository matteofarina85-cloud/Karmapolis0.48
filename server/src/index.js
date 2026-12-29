/* 📡 Karmapolis · centralino (29/12/2026, chiesto da Teo: «trova partita» senza codici).
   NON fa girare la partita: mette solo in contatto i giocatori. La partita resta tra i dispositivi (chi la crea fa da capo).
   Come funziona: chi cerca apre un WebSocket su /sala.
     giocatore → {t:'cerca',k:'versione|modalità|città|posti',max}   server → {t:'entra',code} | {t:'ospita'} | {t:'attendi',n}
     chi ospita → {t:'stanza',code,n,max} poi {t:'agg',n} quando cambia il numero, {t:'chiudi'} quando la partita parte
     se non riesce a entrare → {t:'fallita',code}: gli si cerca un'altra stanza
   La sala non salva niente: lo stato sta solo nei collegamenti aperti.
   💾 Salvataggi in viaggio (29/12): POST /salva mette da parte un salvataggio e dà un codice; POST /prendi lo restituisce. Si cancella dopo 24 ore, o appena è arrivato sull'altro dispositivo. */
import { DurableObject } from 'cloudflare:workers';
import { carta, Cittadino } from './carta.js';
export { Cittadino };

const ORIGINI = [/^https:\/\/matteofarina85-cloud\.github\.io$/, /^https:\/\/(www\.)?uno-come-voi\.com$/, /^https:\/\/[a-z0-9-]+\.itch\.(io|zone)$/, /^http:\/\/(localhost|127\.0\.0\.1)(:\d+)?$/];
const okOrigine = o => !!o && ORIGINI.some(r => r.test(o));
const ATTESA_HOST = 20000; // chi deve ospitare ha 20 s per aprire la stanza
const VIVO = 50000;        // oltre 50 s senza segnali il collegamento è morto

const PESO = 60000, ALFA = '23456789ABCDEFGHJKMNPQRSTUVWXYZ'; // niente 0 O 1 I L: si confondono
function nuovoCodice() { let c = ''; while (c.length < 8) for (const b of crypto.getRandomValues(new Uint8Array(12))) if (b < 248 && c.length < 8) c += ALFA[b % 31]; return c; }

/* una cassetta per ogni codice: si svuota da sola dopo 24 ore */
export class Cassa extends DurableObject {
  async metti(v, ms = 24 * 3600 * 1000) { if (await this.ctx.storage.get('v')) return false; await this.ctx.storage.put('v', v); await this.ctx.storage.setAlarm(Date.now() + ms); return true; }
  async prendi() { const v = await this.leggi(); if (v) await this.butta(); return v; }
  async leggi() { return (await this.ctx.storage.get('v')) || null; }
  async butta() { await this.ctx.storage.deleteAlarm(); await this.ctx.storage.deleteAll(); }
  async alarm() { await this.ctx.storage.deleteAll(); }
}

export default {
  async fetch(req, env) {
    const u = new URL(req.url), o = req.headers.get('Origin');
    const H = { 'Cache-Control': 'no-store', 'Vary': 'Origin', ...(okOrigine(o) ? { 'Access-Control-Allow-Origin': o } : {}) };
    if (u.pathname === '/') return new Response('Karmapolis: il centralino funziona 📡', { headers: { ...H, 'Content-Type': 'text/plain; charset=utf-8' } });
    const sala = () => env.SALA.get(env.SALA.idFromName('sala'), { locationHint: 'weur' });
    if (u.pathname === '/stato') return Response.json(await sala().stato(), { headers: H });
    if (u.pathname === '/sala') {
      if (req.headers.get('Upgrade') !== 'websocket') return new Response('Serve un WebSocket', { status: 426, headers: H });
      if (!okOrigine(o)) return new Response('Origine non ammessa', { status: 403 });
      return sala().fetch(req);
    }
    if (req.method === 'POST' && (u.pathname === '/salva' || u.pathname === '/prendi')) {
      if (!okOrigine(o)) return new Response('Origine non ammessa', { status: 403 });
      const t = await req.text(); if (t.length > PESO) return Response.json({ err: 'troppo grande' }, { status: 413, headers: H });
      let d; try { d = JSON.parse(t); } catch { return Response.json({ err: 'non valido' }, { status: 400, headers: H }); }
      const cassa = c => env.CASSA.get(env.CASSA.idFromName(c), { locationHint: 'weur' });
      if (u.pathname === '/salva') {
        if (!d || typeof d.dati !== 'object' || !d.dati) return Response.json({ err: 'non valido' }, { status: 400, headers: H });
        for (let k = 0; k < 3; k++) { const c = nuovoCodice(); if (await cassa(c).metti(JSON.stringify(d.dati))) return Response.json({ code: c, ore: 24 }, { headers: H }); }
        return Response.json({ err: 'riprova' }, { status: 503, headers: H });
      }
      const c = String(d && d.code || '').toUpperCase(); if (!/^[2-9A-HJKMNP-Z]{8}$/.test(c)) return Response.json({ err: 'codice sbagliato' }, { status: 400, headers: H });
      if (d.fine) { await cassa(c).butta(); return Response.json({ ok: 1 }, { headers: H }); }
      const v = await cassa(c).leggi(); return v ? Response.json({ dati: JSON.parse(v) }, { headers: H }) : Response.json({ err: 'codice sbagliato o scaduto' }, { status: 404, headers: H });
    }
    const q = await carta(req, env, u, H, okOrigine); if (q) return q;
    return new Response('Non trovato', { status: 404, headers: H });
  }
};

export class Sala extends DurableObject {
  constructor(ctx, env) { super(ctx, env); ctx.setWebSocketAutoResponse(new WebSocketRequestResponsePair('ping', 'pong')); }

  async fetch() {
    if (this.ctx.getWebSockets().length > 2000) return new Response('Sala piena', { status: 503 });
    const [cli, srv] = Object.values(new WebSocketPair());
    this.ctx.acceptWebSocket(srv);
    srv.serializeAttachment({ s: 'nuovo', t: Date.now(), v: Date.now(), m: 0 });
    return new Response(null, { status: 101, webSocket: cli });
  }

  lista() { // tutti i collegamenti vivi, con il loro stato
    const ora = Date.now(), L = [];
    for (const ws of this.ctx.getWebSockets()) {
      if (ws.readyState !== 1) continue;
      const a = ws.deserializeAttachment(); if (!a) continue;
      const p = this.ctx.getWebSocketAutoResponseTimestamp(ws);
      if (ora - Math.max(a.v, p ? p.getTime() : 0) > VIVO) { try { ws.close(4000, 'inattivo'); } catch {} continue; }
      L.push({ ws, a });
    }
    return L;
  }
  salva(q) { q.ws.serializeAttachment(q.a); }
  manda(q, o) { try { q.ws.send(JSON.stringify(o)); } catch {} }

  stato() { const L = this.lista(); return { cercano: L.filter(q => ['cerca', 'ospita'].includes(q.a.s)).length, stanze: L.filter(q => q.a.s === 'stanza').length, inStanza: L.reduce((n, q) => n + (q.a.s === 'stanza' ? q.a.n : 0), 0) }; }

  async webSocketMessage(ws, m) {
    if (typeof m !== 'string' || m.length > 400) return ws.close(1008, 'messaggio non valido');
    let d; try { d = JSON.parse(m); } catch { return ws.close(1008, 'messaggio non valido'); }
    const L = this.lista(), q = L.find(x => x.ws === ws); if (!q || !d) return;
    const a = q.a, ora = Date.now(), prima = a.k; a.v = ora; if (++a.m > 300) return ws.close(1008, 'troppi messaggi');
    const codice = /^\d{4}$/.test(d.code) ? String(d.code) : null, posti = Math.max(2, Math.min(16, d.max | 0));
    if (d.t === 'cerca' && typeof d.k === 'string' && d.k.length <= 60) Object.assign(a, { s: 'cerca', k: d.k, max: posti, t: ora, no: [], code: null });
    else if (d.t === 'stanza' && codice && a.k && (a.s === 'ospita' || a.s === 'stanza' || a.s === 'cerca')) Object.assign(a, { s: 'stanza', code: codice, n: Math.max(1, Math.min(16, d.n | 0)), max: posti });
    else if (d.t === 'agg' && a.s === 'stanza') a.n = Math.max(1, Math.min(16, d.n | 0));
    else if (d.t === 'chiudi') a.s = 'fermo';
    else if (d.t === 'fallita' && codice && a.k) {
      const r = L.find(x => x.a.s === 'stanza' && x.a.code === codice); if (r && a.s === 'manda') { r.a.n = Math.max(1, r.a.n - 1); this.salva(r); }
      a.s = 'cerca'; a.no = [...(a.no || []), codice].slice(-8);
    } else return;
    this.salva(q); await this.abbina(a.k || prima, L);
  }

  async abbina(k, L = this.lista()) {
    if (!k) return; const ora = Date.now(), Q = L.filter(q => q.a.k === k);
    for (const q of Q) if (q.a.s === 'ospita' && ora - q.a.h > ATTESA_HOST) { q.a.s = 'fermo'; this.salva(q); this.manda(q, { t: 'scaduto' }); }
    const stanze = Q.filter(q => q.a.s === 'stanza'), cerca = Q.filter(q => q.a.s === 'cerca').sort((x, y) => x.a.t - y.a.t), resto = [];
    for (const q of cerca) { // prima le stanze più piene, così le partite si completano
      const r = stanze.filter(x => x.a.n < x.a.max && !q.a.no.includes(x.a.code)).sort((x, y) => y.a.n - x.a.n)[0];
      if (!r) { resto.push(q); continue; }
      r.a.n++; this.salva(r); q.a.s = 'manda'; q.a.code = r.a.code; this.salva(q); this.manda(q, { t: 'entra', code: r.a.code });
    }
    let posti = Q.filter(q => q.a.s === 'ospita').reduce((n, q) => n + q.a.max - 1, 0);
    for (const q of resto) {
      if (posti > 0) { posti--; this.manda(q, { t: 'attendi', n: resto.length }); continue; }
      q.a.s = 'ospita'; q.a.h = ora; this.salva(q); this.manda(q, { t: 'ospita' }); posti += q.a.max - 1;
    }
    const h = L.filter(q => q.a.s === 'ospita').map(q => q.a.h); // sveglia per il primo che scade, in qualunque modalità
    if (h.length) await this.ctx.storage.setAlarm(Math.max(ora + 100, Math.min(...h) + ATTESA_HOST + 200));
  }

  async alarm() { for (const k of new Set(this.lista().map(q => q.a.k).filter(Boolean))) await this.abbina(k); }
  async webSocketClose(ws) { const a = ws.deserializeAttachment(); try { ws.close(); } catch {} if (a && a.k) await this.abbina(a.k); }
  async webSocketError(ws) { await this.webSocketClose(ws); }
}
