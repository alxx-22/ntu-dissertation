// NTU NOW (Brightspace) collector. Run in a logged-in now.ntu.ac.uk tab (Claude runs it via the browser tool).
// Walks each module's content TOC, fetches every file topic + HTML page + course files linked from HTML pages,
// builds one uncompressed zip in memory (with _manifest.json) and starts a single download: NTU-NOW-2026-27.zip.
// Then: unpack.ps1 -> build-index.ps1. Update MODS each academic year (ids come from
// /d2l/api/lp/1.64/enrollments/myenrollments/?orgUnitTypeId=3).
window.__dlPromise = (async () => {
const MODS = {1176319:'MATH30461 Partial Differential Equations',1176320:'MATH30451 Linear Systems',1176322:'MATH30421 Stochastic Processes',1176323:'MATH30411 Numerical Analysis and Dynamical Systems',1176324:'MATH30324 Project and Professional Skills',1210694:'_Course Info - Mathematics 2026-27'};
const ZIPNAME = 'NTU-NOW-2026-27.zip';
const st = window.__dl = {status:'listing', done:0, queued:0, bytes:0, errors:[]};
const san = s => (s||'').replace(/[<>:"/\\|?*\x00-\x1f]/g,' ').replace(/\s+/g,' ').trim().replace(/[. ]+$/,'').slice(0,90) || 'untitled';
const seg = s => san(s).slice(0,60).trim().replace(/[. ]+$/,'');
const pad = n => String(n).padStart(2,'0');
const extOf = u => { let p=(u||'').split('?')[0].split('#')[0]; try{p=decodeURIComponent(p)}catch(e){} const m=p.match(/\.([A-Za-z0-9]{1,5})\s*$/); return m?m[1].toLowerCase():''; };
const CT = {'application/pdf':'pdf','application/msword':'doc','application/vnd.openxmlformats-officedocument.wordprocessingml.document':'docx','application/vnd.openxmlformats-officedocument.presentationml.presentation':'pptx','application/vnd.openxmlformats-officedocument.spreadsheetml.sheet':'xlsx','application/zip':'zip','text/plain':'txt','text/html':'html','image/png':'png','image/jpeg':'jpg'};
const DOC = /^(pdf|docx?|pptx?|xlsx?|m|zip|tex|txt|csv|ipynb|py|r|png|jpe?g)$/;
const queue = [], manifest = [], entries = [], used = new Set(), seen = new Map(), extSeen = new Set();
const uniq = (dir,name,ext) => { let p=`${dir}/${name}.${ext}`, k=2; while(used.has(p.toLowerCase())) p=`${dir}/${name} (${k++}).${ext}`; used.add(p.toLowerCase()); return p; };
for (const [id,mname] of Object.entries(MODS)) {
  const toc = await fetch(`/d2l/api/le/1.100/${id}/content/toc`).then(r=>r.json());
  const walk = (mods,dir,crumbs) => mods.forEach((m,i) => {
    const d = dir+'/'+pad(i+1)+' '+seg(m.Title), c = crumbs.concat(m.Title);
    (m.Topics||[]).forEach(t => {
      const base = {module:mname, orgUnitId:+id, section:c.join(' > '), title:t.Title, topicId:t.TopicId, viewUrl:`https://${location.host}/d2l/le/content/${id}/viewContent/${t.TopicId}/View`, sourceUrl:t.Url};
      const abs = t.Url ? new URL(t.Url, location.origin) : null;
      if (t.TypeIdentifier==='Link' || !abs || abs.host!==location.host) { manifest.push({...base, kind:'link'}); return; }
      const e = extOf(t.Url);
      queue.push({...base, dir:d, abs, kind:(e==='html'||e==='htm')?'html':'file'});
    });
    walk(m.Modules||[], d, c);
  });
  walk(toc.Modules, san(mname), []);
}
st.status='downloading'; st.queued=queue.length;
let qi=0, inflight=0;
const handle = async (t) => {
  const key = t.abs.origin+t.abs.pathname;
  if (seen.has(key)) { manifest.push({module:t.module, orgUnitId:t.orgUnitId, section:t.section, title:t.title, kind:t.kind, topicId:t.topicId, viewUrl:t.viewUrl, sourceUrl:t.abs.href, foundOn:t.foundOn, savedPath:seen.get(key), duplicateOf:true}); return; }
  seen.set(key, null);
  const r = await fetch(t.abs.href);
  if (!r.ok) throw new Error('HTTP '+r.status);
  const ct = (r.headers.get('content-type')||'').split(';')[0].trim();
  const buf = await r.arrayBuffer();
  let ext = t.kind==='html' ? 'html' : (extOf(t.abs.pathname) || CT[ct] || 'bin');
  const name = san(String(t.title).replace(new RegExp('\\.'+ext+'\\s*$','i'),''));
  const path = uniq(t.dir, name, ext);
  seen.set(key, path); entries.push({path, data:buf}); st.bytes += buf.byteLength;
  manifest.push({module:t.module, orgUnitId:t.orgUnitId, section:t.section, title:t.title, kind:t.kind, topicId:t.topicId, viewUrl:t.viewUrl, sourceUrl:t.abs.href, foundOn:t.foundOn, savedPath:path, size:buf.byteLength});
  if (t.kind==='html') {
    const doc = new DOMParser().parseFromString(new TextDecoder().decode(buf),'text/html');
    for (const a of doc.querySelectorAll('a[href],iframe[src],embed[src],object[data]')) {
      const h = a.getAttribute('href')||a.getAttribute('src')||a.getAttribute('data');
      if (!h || h.startsWith('#') || /^(mailto|javascript):/i.test(h)) continue;
      let u; try { u = new URL(h, t.abs.href); } catch(e) { continue; }
      const lt = (a.innerText||a.textContent||'').trim().slice(0,120);
      if (u.host===location.host && u.pathname.includes('/content/enforced/') && DOC.test(extOf(u.pathname))) {
        let fn = u.pathname.split('/').pop(); try{fn=decodeURIComponent(fn)}catch(e){}
        queue.push({module:t.module, orgUnitId:t.orgUnitId, section:t.section, title:fn.replace(/\.[^.]+$/,''), kind:'linked-file', dir:t.dir, abs:u, foundOn:t.title, viewUrl:t.viewUrl});
        st.queued++;
      } else if (/^https?:$/.test(u.protocol) && u.host!==location.host) {
        const k = t.module+'|'+u.href; if (extSeen.has(k)) continue; extSeen.add(k);
        manifest.push({module:t.module, orgUnitId:t.orgUnitId, section:t.section, title:lt||u.href, kind:'external-link', sourceUrl:u.href, foundOn:t.title});
      }
    }
  }
};
const worker = async () => { while (true) { if (qi < queue.length) { const t = queue[qi++]; inflight++; try { await handle(t); } catch(e) { st.errors.push(t.title+' :: '+e.message); manifest.push({module:t.module, section:t.section, title:t.title, kind:t.kind, sourceUrl:t.abs&&t.abs.href, error:e.message}); } inflight--; st.done++; } else if (inflight>0) { await new Promise(r=>setTimeout(r,150)); } else break; } };
await Promise.all([worker(),worker(),worker(),worker()]);
st.status='zipping';
entries.push({path:'_manifest.json', data:new TextEncoder().encode(JSON.stringify({generated:new Date().toISOString(), source:location.origin, items:manifest},null,1)).buffer});
const T = new Uint32Array(256); for (let n=0;n<256;n++){let c=n; for(let k=0;k<8;k++) c = c&1 ? 0xEDB88320^(c>>>1) : c>>>1; T[n]=c>>>0;}
const crc32 = u8 => { let c=0xFFFFFFFF; for (let i=0;i<u8.length;i++) c = T[(c^u8[i])&0xFF]^(c>>>8); return (c^0xFFFFFFFF)>>>0; };
const enc = new TextEncoder(), now = new Date();
const dt = ((now.getHours()<<11)|(now.getMinutes()<<5)|(now.getSeconds()>>1))&0xFFFF, dd = (((now.getFullYear()-1980)<<9)|((now.getMonth()+1)<<5)|now.getDate())&0xFFFF;
const parts=[], cd=[]; let off=0;
for (const e of entries) {
  const name = enc.encode(e.path), data = new Uint8Array(e.data), crc = crc32(data);
  const lh = new DataView(new ArrayBuffer(30));
  lh.setUint32(0,0x04034b50,true); lh.setUint16(4,20,true); lh.setUint16(6,0x0800,true); lh.setUint16(8,0,true); lh.setUint16(10,dt,true); lh.setUint16(12,dd,true); lh.setUint32(14,crc,true); lh.setUint32(18,data.length,true); lh.setUint32(22,data.length,true); lh.setUint16(26,name.length,true); lh.setUint16(28,0,true);
  parts.push(lh.buffer, name, data);
  const ch = new DataView(new ArrayBuffer(46));
  ch.setUint32(0,0x02014b50,true); ch.setUint16(4,20,true); ch.setUint16(6,20,true); ch.setUint16(8,0x0800,true); ch.setUint16(10,0,true); ch.setUint16(12,dt,true); ch.setUint16(14,dd,true); ch.setUint32(16,crc,true); ch.setUint32(20,data.length,true); ch.setUint32(24,data.length,true); ch.setUint16(28,name.length,true); ch.setUint16(30,0,true); ch.setUint16(32,0,true); ch.setUint16(34,0,true); ch.setUint16(36,0,true); ch.setUint32(38,0,true); ch.setUint32(42,off,true);
  cd.push(ch.buffer, name);
  off += 30 + name.length + data.length;
}
const cdSize = cd.reduce((s,p)=>s+p.byteLength,0);
const eo = new DataView(new ArrayBuffer(22)); eo.setUint32(0,0x06054b50,true); eo.setUint16(8,entries.length,true); eo.setUint16(10,entries.length,true); eo.setUint32(12,cdSize,true); eo.setUint32(16,off,true);
const zip = window.__zip = new Blob([...parts, ...cd, eo.buffer], {type:'application/zip'});
st.files = entries.length; st.zipBytes = zip.size;
const u = URL.createObjectURL(zip); const a = document.createElement('a'); a.href = u; a.download = ZIPNAME; document.body.appendChild(a); a.click(); a.remove();
st.status='download triggered';
})().catch(e => { window.__dl.status = 'failed: '+e.message; });
'started';
