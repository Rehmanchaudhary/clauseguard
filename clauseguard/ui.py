PAGE = r"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ClauseGuard — Contract Risk Copilot</title>
<style>
:root{--bg:#0b1020;--card:#141b33;--ink:#e8ecf8;--mut:#9aa6c7;--acc:#6c8cff;--bad:#ff6b6b;--warn:#ffb84d;--ok:#3ddc97}
*{box-sizing:border-box}body{margin:0;font-family:Inter,system-ui,sans-serif;background:var(--bg);color:var(--ink)}
header{display:flex;justify-content:space-between;align-items:center;padding:18px 28px;border-bottom:1px solid #232c4d}
.logo{font-weight:800;font-size:22px}.logo span{color:var(--acc)}
main{max-width:1100px;margin:auto;padding:28px}
.hero h1{font-size:40px;margin:8px 0}.hero p{color:var(--mut);max-width:640px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:18px}@media(max-width:800px){.grid{grid-template-columns:1fr}}
.card{background:var(--card);border:1px solid #232c4d;border-radius:16px;padding:20px}
input,textarea{width:100%;background:#0e1430;color:var(--ink);border:1px solid #2a3560;border-radius:10px;padding:11px;margin:6px 0}
textarea{min-height:220px}button{background:var(--acc);color:#fff;border:0;border-radius:10px;padding:11px 18px;font-weight:700;cursor:pointer}
button.ghost{background:transparent;border:1px solid #2a3560;color:var(--ink)}
.score{font-size:56px;font-weight:800}.bar{height:10px;background:#232c4d;border-radius:99px;overflow:hidden}
.bar i{display:block;height:100%;background:linear-gradient(90deg,var(--ok),var(--warn),var(--bad))}
.finding{border-left:4px solid var(--warn);padding:10px 14px;margin:10px 0;background:#101736;border-radius:8px}
.finding.high{border-color:var(--bad)}.finding small{color:var(--mut)}
.pill{display:inline-block;padding:3px 10px;border-radius:99px;background:#232c4d;margin:2px;font-size:12px}
.mut{color:var(--mut)} .row{display:flex;gap:10px;flex-wrap:wrap;align-items:center}
.sim{border:1px solid #2a3560;border-radius:12px;padding:14px;margin:10px 0;background:#101736}
.sim table{width:100%;border-collapse:collapse;font-size:14px}.sim th,.sim td{text-align:left;padding:7px 6px;border-bottom:1px solid #232c4d}
.sim .drop{color:var(--ok);font-weight:800}.sim .top3{background:#16224a;border-radius:10px;padding:12px;margin:10px 0}
</style></head><body>
<header><div class="logo">Clause<span>Guard</span></div>
<div class="row"><span id="who" class="mut"></span><span id="usage" class="pill"></span></div></header>
<main>
<section class="hero"><h1>Know the risk before you sign.</h1>
<p>Multi-agent contract review for freelancers, startups and legal ops. Paste a contract — extractor, risk, compliance and summary agents return an evidence-backed risk report in seconds, and the Negotiation Impact Simulator shows exactly how much each fix would drop your risk score. Demo runs fully offline; no API key required.</p></section>
<div class="grid">
<section class="card" id="authCard"><h2>Workspace</h2>
<input id="email" placeholder="Email" value="demo@clauseguard.app">
<input id="password" type="password" placeholder="Password" value="demo12345">
<div class="row"><button onclick="auth('/api/login')">Log in</button>
<button class="ghost" onclick="auth('/api/signup')">Create account</button></div>
<p class="mut">Free plan: 5 analyses/month. Pro and Team plans raise limits and seats.</p>
<h3>Recent analyses</h3><div id="history" class="mut">Log in to see history.</div></section>
<section class="card"><h2>Analyse a contract</h2>
<input id="title" placeholder="Contract title">
<textarea id="text" placeholder="Paste contract text here..."></textarea>
<div class="row"><button onclick="analyze()">Run multi-agent review</button>
<button class="ghost" onclick="sample()">Load sample contract</button></div>
<p id="err" style="color:var(--bad)"></p></section>
</div>
<section class="card" id="result" style="margin-top:18px;display:none"></section>
</main>
<script>
let token=localStorage.getItem('cg_token')||'';
const $=id=>document.getElementById(id);
async function api(path,opts={}){const r=await fetch(path,{headers:{'Content-Type':'application/json',Authorization:'Bearer '+token},...opts});const d=await r.json();if(!r.ok)throw new Error(d.error||r.status);return d}
async function auth(path){try{const d=await api(path,{method:'POST',body:JSON.stringify({email:$('email').value,password:$('password').value})});token=d.token;localStorage.setItem('cg_token',token);me()}catch(e){$('err').textContent=e.message}}
async function me(){if(!token)return;try{const d=await api('/api/me');$('who').textContent=d.email+' · '+d.plan+' plan';$('usage').textContent=d.usage+' / '+d.limit+' analyses';
$('history').innerHTML=d.analyses.map(a=>`<div>#${a.id} ${a.title} — <b>${a.risk_score}</b> (${a.grade})</div>`).join('')||'No analyses yet.'}catch(e){}}
function sample(){$('title').value='SaaS Services Agreement (sample)';
$('text').value=`This Services Agreement is between Acme Technologies Ltd and Client Company Inc dated 12 Jan 2026. The Provider shall deliver software services for USD 12,000 payable within 30 days. This agreement will automatically renew for successive 12 month terms. The Provider may terminate this agreement at any time without cause in its sole discretion. The Client agrees to indemnify the Provider against all claims losses and damages arising from use of the service, and the Client accepts unlimited liability for all losses. All intellectual property and work product created shall be assigned to and be the property of the Provider. The Provider may increase the fees at any time without notice and may use customer data and share personal data with third parties for marketing for any purpose. The service is provided as is and the Provider disclaims all warranties. Any dispute shall be resolved by binding arbitration and the Client waives jury trial rights.`}
async function analyze(){try{$('err').textContent='';const d=await api('/api/analyze',{method:'POST',body:JSON.stringify({title:$('title').value,text:$('text').value})});render(d.report);me()}catch(e){$('err').textContent=e.message}}
function simulator(r){const s=r.negotiation_simulator;if(!s||!s.scenarios.length)return '';
const rows=s.scenarios.map(x=>`<tr><td>${x.rank}</td><td><b>${x.rule.replaceAll('_',' ')}</b>${x.protection_gained?`<br><small class="mut">also adds ${x.protection_gained.replaceAll('_',' ')}</small>`:''}</td><td>${s.current_score} → <b>${x.score_if_fixed}</b> (${x.grade_if_fixed})</td><td class="drop">−${x.score_drop}${s.score_capped?`<br><small class="mut">raw ${s.raw_score} → ${x.raw_score_if_fixed}</small>`:''}</td><td>${x.grade_change||'—'}</td></tr>`).join('');
const top=s.top_3?`<div class="top3"><b>Win the top ${s.top_3.rules.length}:</b> ${s.top_3.rules.map(x=>x.replaceAll('_',' ')).join(' + ')}<br>Score ${s.current_score} (${s.current_grade}) → <b>${s.top_3.score_if_fixed} (${s.top_3.grade_if_fixed})</b> <span class="drop">−${s.top_3.score_drop}</span>${s.score_capped?` <span class="mut">· raw risk ${s.raw_score} → ${s.top_3.raw_score_if_fixed} points</span>`:''}</div>`:'';
return `<h3>Negotiation Impact Simulator</h3><p class="mut">What each fix is worth, ranked by impact. ${s.summary}</p><div class="sim">${top}<table><tr><th>#</th><th>Fix this clause</th><th>Score if fixed</th><th>Drop</th><th>Grade change</th></tr>${rows}</table></div>`}
function render(r){const el=$('result');el.style.display='block';
el.innerHTML=`<div class="row"><div><div class="score">${r.risk_score}</div><div class="mut">Risk score · ${r.grade} · ${r.clause_count} clauses · ${r.word_count} words</div></div></div>
<div class="bar"><i style="width:${r.risk_score}%"></i></div>
<h3>Findings (${r.findings.length})</h3>`+
r.findings.map(f=>`<div class="finding ${f.severity}"><b>${f.rule.replaceAll('_',' ')}</b> <span class="pill">${f.severity}</span><br>${f.explanation}<br><small>Evidence: “${f.evidence}”</small><br><b>Negotiate:</b> ${f.recommendation}</div>`).join('')+
simulator(r)+
`<h3>Missing protections</h3>`+r.protections_missing.map(p=>`<span class="pill">${p.replaceAll('_',' ')}</span>`).join('')+
`<h3>Negotiation playbook</h3><ol>`+r.playbook.map(p=>`<li>${p}</li>`).join('')+`</ol>
<p class="mut">Parties: ${r.parties.join(', ')||'—'} · Amounts: ${r.amounts.join(', ')||'—'} · Dates: ${r.dates.join(', ')||'—'}</p>
<p class="mut">ClauseGuard is a review aid, not legal advice.</p>`}
me();
</script></body></html>"""
