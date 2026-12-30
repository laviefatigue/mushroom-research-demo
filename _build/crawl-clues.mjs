
// Crawl independent food businesses near NW Portland metro and look for the video's "clues":
// (1) local-sourcing language, (2) mushroom use on the menu, (3) species named.
import fs from 'node:fs';
import path from 'node:path';
const base = path.join(path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Za-z]:)/,'$1')), '..', 'source', 'data') + path.sep;
const data = JSON.parse(fs.readFileSync(base + 'osm-businesses.json', 'utf8'));
const KINDS = new Set(['restaurant','cafe','bar','pub','food_court','greengrocer','deli','health_food','butcher','farm','supermarket','marketplace']);
const MAXKM = Number(process.argv[2] || 25);
const targets = data.independent.filter(e => e.web && KINDS.has(e.kind) && e.km <= MAXKM);
const UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36';
const LOCAL = /\b(locally[- ]sourced|local(ly)? (farms?|growers?|producers?|ingredients|purveyors|foragers?)|farm[- ]to[- ]table|seasonal(ly)?|sourced? from (local|nearby|oregon|pacific northwest)|pacific northwest (farms|ingredients)|oregon[- ]grown|our farmers|partner farms|from the farm|foraged)\b/i;
const MUSH = /\bmushrooms?\b|\bshiitake\b|\bmaitake\b|\bchanterelles?\b|\bmorels?\b|\boyster mushrooms?\b|\blion'?s mane\b|\bking trumpet\b|\benoki\b|\bporcini\b|\bhen of the woods\b|\bchestnut mushrooms?\b|\bcremini\b|\bportobello\b|\bfungi\b/gi;
const SPECIES = {oyster:/oyster mushroom|blue oyster|pearl oyster|golden oyster|pink oyster|\boyster(s)? mushroom/i, lions_mane:/lion'?s mane/i, shiitake:/shiitake/i, maitake:/maitake|hen of the woods/i, king_trumpet:/king trumpet|king oyster|eryngii/i, chanterelle:/chanterelle/i, morel:/morel/i, enoki:/enoki/i, chestnut:/chestnut mushroom|pholiota/i, porcini:/porcini/i, cremini:/cremini|crimini|portobello|button mushroom/i, wild:/wild mushroom|foraged mushroom/i};
const MENU_LINK = /href=["']([^"'#]*(menu|food|dinner|lunch|brunch|eat|our-food|happy-hour)[^"'#]*)["']/gi;
function clean(html){ return html.replace(/<script[\s\S]*?<\/script>/gi,' ').replace(/<style[\s\S]*?<\/style>/gi,' ').replace(/<[^>]+>/g,' ').replace(/&amp;/g,'&').replace(/&#39;|&rsquo;|&#8217;/g,"'").replace(/&nbsp;/g,' ').replace(/\s+/g,' '); }
async function get(url, ms=12000){ const ctl = new AbortController(); const t = setTimeout(()=>ctl.abort(), ms); try { const r = await fetch(url, {headers:{'User-Agent':UA,'Accept':'text/html'}, redirect:'follow', signal:ctl.signal}); const ct = r.headers.get('content-type')||''; if (!ct.includes('html')) return {status:r.status, html:'', url:r.url}; const html = (await r.text()).slice(0, 1_500_000); return {status:r.status, html, url:r.url}; } catch(e){ return {status:0, html:'', err:String(e.message||e).slice(0,60)}; } finally { clearTimeout(t); } }
function norm(u){ if(!/^https?:/i.test(u)) u = 'http://' + u; return u; }
function snippet(text, re){ const m = re.exec(text); re.lastIndex = 0; if(!m) return ''; const i = m.index; return text.slice(Math.max(0,i-90), i+110).trim(); }
async function one(e){
  const out = {id:e.id, name:e.name, kind:e.kind, cuisine:e.cuisine, km:e.km, web:e.web, city:e.city, lat:e.lat, lon:e.lon, status:0, pages:0, local:false, localSnip:'', mushCount:0, mushSnip:'', species:[], jsHeavy:false};
  const home = await get(norm(e.web)); out.status = home.status; if(home.err) out.err = home.err;
  if (!home.html) return out;
  let texts = [clean(home.html)]; out.pages = 1;
  const links = new Set(); let m; MENU_LINK.lastIndex = 0;
  while ((m = MENU_LINK.exec(home.html)) && links.size < 3) { try { const u = new URL(m[1], home.url).href; if (/\.(pdf|jpg|png)$/i.test(u)) continue; if (new URL(u).host === new URL(home.url).host) links.add(u); } catch {} }
  for (const u of links) { const p = await get(u, 10000); if (p.html) { texts.push(clean(p.html)); out.pages++; } }
  const all = texts.join(' ');
  out.jsHeavy = all.length < 600;
  if (LOCAL.test(all)) { out.local = true; out.localSnip = snippet(all, new RegExp(LOCAL.source,'i')); }
  const mm = all.match(MUSH); out.mushCount = mm ? mm.length : 0;
  if (out.mushCount) out.mushSnip = snippet(all, /\b(mushrooms?|shiitake|maitake|chanterelles?|oyster mushrooms?|lion'?s mane|king trumpet|fungi)\b/i);
  out.species = Object.entries(SPECIES).filter(([k,re]) => re.test(all)).map(([k]) => k);
  return out;
}
const results = []; let i = 0; const CONC = 16;
async function worker(){ while (i < targets.length) { const e = targets[i++]; results.push(await one(e)); if (results.length % 100 === 0) console.error('done', results.length, '/', targets.length); } }
const t0 = Date.now();
await Promise.all(Array.from({length: CONC}, worker));
fs.writeFileSync(base + 'crawl-results.json', JSON.stringify({crawled:'2026-11-24', maxKm:MAXKM, n:results.length, results}, null, 0));
const ok = results.filter(r=>r.pages>0);
console.log(JSON.stringify({targets:targets.length, reachable:ok.length, local:ok.filter(r=>r.local).length, mushroom:ok.filter(r=>r.mushCount>0).length, both:ok.filter(r=>r.local&&r.mushCount>0).length, jsHeavy:ok.filter(r=>r.jsHeavy).length, secs:Math.round((Date.now()-t0)/1000)}));
