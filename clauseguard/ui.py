PAGE = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="ClauseGuard is a multi-agent contract risk copilot with evidence-backed findings and a Negotiation Impact Simulator.">
<title>ClauseGuard — Contract Risk Copilot</title>
<style>
:root{
  --bg:#060a13;--bg2:#0a101f;--panel:#0d1526;--panel2:#111c33;--line:#1e2a47;--line2:#2a3a5f;
  --ink:#eef2fb;--mut:#9fb0cf;--dim:#6f81a3;--acc:#5b8cff;--acc2:#8b5cf6;--cyan:#22d3ee;
  --ok:#34d399;--warn:#fbbf24;--bad:#fb7185;--radius:18px;
  --shadow:0 24px 60px rgba(0,0,0,.45);
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font-family:Inter,ui-sans-serif,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;line-height:1.55;-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}
.wrap{max-width:1180px;margin:0 auto;padding:0 24px}
.mut{color:var(--mut)} .dim{color:var(--dim)}
/* ---------- nav ---------- */
nav{position:sticky;top:0;z-index:50;backdrop-filter:blur(14px);background:rgba(6,10,19,.78);border-bottom:1px solid rgba(30,42,71,.7)}
.nav-in{display:flex;align-items:center;gap:28px;height:66px}
.logo{display:flex;align-items:center;gap:11px;font-weight:800;font-size:20px;letter-spacing:-.02em}
.logo-mark{width:36px;height:36px;border-radius:10px;display:grid;place-items:center;background:linear-gradient(135deg,var(--acc),var(--acc2));box-shadow:0 8px 24px rgba(91,140,255,.4)}
.logo span{color:var(--acc)}
.nav-links{display:flex;gap:24px;margin-left:8px;font-size:14.5px;color:var(--mut)}
.nav-links a:hover{color:var(--ink)}
.nav-right{margin-left:auto;display:flex;align-items:center;gap:12px}
.pill{display:inline-flex;align-items:center;gap:7px;padding:5px 12px;border:1px solid var(--line2);border-radius:99px;font-size:12.5px;color:var(--mut);background:rgba(17,28,51,.6)}
.pill .dot{width:7px;height:7px;border-radius:50%;background:var(--ok);box-shadow:0 0 10px var(--ok)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:9px;border:0;cursor:pointer;font:inherit;font-weight:700;font-size:15px;
  padding:12px 22px;border-radius:12px;color:#fff;background:linear-gradient(135deg,var(--acc),var(--acc2));
  box-shadow:0 10px 28px rgba(91,140,255,.35);transition:transform .15s ease,box-shadow .15s ease}
.btn:hover{transform:translateY(-1px);box-shadow:0 14px 34px rgba(91,140,255,.45)}
.btn:active{transform:translateY(0)}
.btn.ghost{background:rgba(17,28,51,.7);border:1px solid var(--line2);color:var(--ink);box-shadow:none}
.btn.ghost:hover{border-color:var(--acc)}
.btn.small{padding:9px 16px;font-size:14px;border-radius:10px;white-space:nowrap}
.btn[disabled]{opacity:.55;cursor:wait;transform:none}
/* ---------- hero ---------- */
.hero{position:relative;overflow:hidden;padding:86px 0 70px;
  background:
   radial-gradient(720px 420px at 82% -10%,rgba(139,92,246,.28),transparent 62%),
   radial-gradient(760px 460px at 8% 0%,rgba(34,211,238,.16),transparent 60%),
   linear-gradient(180deg,var(--bg2),var(--bg))}
.hero:before{content:"";position:absolute;inset:0;
  background-image:linear-gradient(rgba(91,140,255,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(91,140,255,.05) 1px,transparent 1px);
  background-size:54px 54px;mask-image:radial-gradient(900px 520px at 50% 0%,#000 30%,transparent 78%)}
.hero-grid{position:relative;display:grid;grid-template-columns:1.05fr .95fr;gap:54px;align-items:center}
.eyebrow{display:inline-flex;gap:8px;align-items:center;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--cyan);
  border:1px solid rgba(34,211,238,.35);background:rgba(34,211,238,.08);padding:6px 13px;border-radius:99px}
.hero h1{font-size:clamp(38px,5.2vw,60px);line-height:1.06;letter-spacing:-.03em;margin:22px 0 18px}
.hero h1 .grad{background:linear-gradient(92deg,var(--cyan),var(--acc) 45%,var(--acc2));-webkit-background-clip:text;background-clip:text;color:transparent}
.hero p.lead{font-size:18px;color:var(--mut);max-width:560px;margin:0 0 30px}
.hero-cta{display:flex;gap:14px;flex-wrap:wrap;align-items:center}
.hero-note{margin-top:18px;font-size:13.5px;color:var(--dim)}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:44px;position:relative}
.stat{border:1px solid var(--line);background:rgba(13,21,38,.72);border-radius:14px;padding:16px 18px}
.stat b{display:block;font-size:26px;letter-spacing:-.02em}
.stat span{font-size:13px;color:var(--mut)}
/* product preview */
.preview{background:linear-gradient(180deg,rgba(23,35,61,.92),rgba(11,18,34,.96));border:1px solid var(--line2);border-radius:22px;box-shadow:var(--shadow);padding:22px;position:relative}
.preview:before{content:"";position:absolute;inset:-1px;border-radius:22px;padding:1px;background:linear-gradient(140deg,rgba(34,211,238,.55),transparent 35%,transparent 65%,rgba(139,92,246,.55));
  -webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;pointer-events:none}
.preview-head{display:flex;justify-content:space-between;align-items:center;margin-bottom:16px}
.preview-head .t{font-weight:700;font-size:14.5px}
.tag{font-size:11.5px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;padding:4px 10px;border-radius:99px}
.tag.crit{background:rgba(251,113,133,.15);color:var(--bad);border:1px solid rgba(251,113,133,.4)}
.tag.high{background:rgba(251,191,36,.13);color:var(--warn);border:1px solid rgba(251,191,36,.38)}
.tag.med{background:rgba(91,140,255,.14);color:#93b4ff;border:1px solid rgba(91,140,255,.4)}
.tag.low{background:rgba(52,211,153,.13);color:var(--ok);border:1px solid rgba(52,211,153,.38)}
.gauge-row{display:flex;gap:20px;align-items:center}
.gauge{position:relative;width:168px;flex:none}
.gauge svg{width:100%;display:block}
.gauge .num{position:absolute;left:0;right:0;bottom:2px;text-align:center}
.gauge .num b{font-size:42px;letter-spacing:-.03em;line-height:1}
.gauge .num span{display:block;font-size:12px;color:var(--mut);margin-top:3px}
.mini-findings{flex:1;display:grid;gap:9px;min-width:0}
.mini{display:flex;justify-content:space-between;gap:10px;align-items:center;background:rgba(6,10,19,.55);border:1px solid var(--line);border-radius:11px;padding:10px 13px;font-size:13.5px}
.mini b{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.mini .drop{color:var(--ok);font-weight:800;white-space:nowrap}
.preview-foot{margin-top:16px;border-top:1px solid var(--line);padding-top:14px;display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;font-size:13.5px;color:var(--mut)}
.preview-foot b{color:var(--ink)}
/* ---------- sections ---------- */
section.block{padding:78px 0}
.sec-head{max-width:720px;margin-bottom:42px}
.sec-head.center{margin-left:auto;margin-right:auto;text-align:center}
.sec-head h2{font-size:clamp(28px,3.6vw,40px);letter-spacing:-.025em;line-height:1.12;margin:14px 0 12px}
.sec-head p{color:var(--mut);font-size:16.5px;margin:0}
.kicker{font-size:12.5px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--acc)}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.card{background:linear-gradient(180deg,var(--panel2),var(--panel));border:1px solid var(--line);border-radius:var(--radius);padding:26px;transition:border-color .2s ease,transform .2s ease}
.card:hover{border-color:var(--line2);transform:translateY(-3px)}
.icon{width:46px;height:46px;border-radius:13px;display:grid;place-items:center;margin-bottom:17px;
  background:linear-gradient(135deg,rgba(91,140,255,.22),rgba(139,92,246,.22));border:1px solid rgba(91,140,255,.35);color:#a9c2ff}
.card h3{margin:0 0 9px;font-size:18px;letter-spacing:-.01em}
.card p{margin:0;color:var(--mut);font-size:14.8px}
.card .step{font-size:12px;font-weight:800;color:var(--dim);letter-spacing:.09em;text-transform:uppercase;margin-bottom:12px;display:block}
.agent-flow{display:flex;align-items:stretch;gap:0}
.agent-flow .card{flex:1}
.flow-arrow{align-self:center;color:var(--dim);padding:0 7px;flex:none}
/* simulator showcase */
.showcase{display:grid;grid-template-columns:.92fr 1.08fr;gap:48px;align-items:center}
.checks{list-style:none;margin:24px 0 0;padding:0;display:grid;gap:13px}
.checks li{display:flex;gap:12px;color:var(--mut);font-size:15.5px}
.checks svg{flex:none;margin-top:3px;color:var(--ok)}
.checks b{color:var(--ink)}
.sim-panel{background:linear-gradient(180deg,var(--panel2),var(--panel));border:1px solid var(--line2);border-radius:20px;padding:26px;box-shadow:var(--shadow)}
.sim-row{display:grid;grid-template-columns:26px 1fr auto;gap:12px;align-items:center;padding:13px 0;border-bottom:1px solid var(--line)}
.sim-row:last-of-type{border-bottom:0}
.rank{width:26px;height:26px;border-radius:8px;display:grid;place-items:center;font-size:13px;font-weight:800;background:rgba(91,140,255,.16);color:#a9c2ff;border:1px solid rgba(91,140,255,.35)}
.sim-row .name{font-weight:700;font-size:15px}
.sim-row .sub{font-size:13px;color:var(--dim)}
.sim-bar{height:7px;border-radius:99px;background:#1a2745;margin-top:8px;overflow:hidden}
.sim-bar i{display:block;height:100%;border-radius:99px;background:linear-gradient(90deg,var(--cyan),var(--ok))}
.sim-score{text-align:right;font-size:14px;color:var(--mut);white-space:nowrap}
.sim-score b{color:var(--ink);font-size:17px}
.sim-score .drop{color:var(--ok);font-weight:800}
.top3{margin-top:18px;border:1px solid rgba(52,211,153,.4);background:rgba(52,211,153,.08);border-radius:14px;padding:16px 18px;font-size:15px}
.top3 b{color:var(--ok)}
/* pricing */
.plans{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;align-items:stretch}
.plan{position:relative;display:flex;flex-direction:column}
.plan.pop{border-color:rgba(91,140,255,.65);background:linear-gradient(180deg,#16264a,var(--panel));box-shadow:0 20px 50px rgba(37,72,160,.35)}
.pop-badge{position:absolute;top:-13px;left:50%;transform:translateX(-50%);background:linear-gradient(135deg,var(--acc),var(--acc2));color:#fff;
  font-size:12px;font-weight:800;letter-spacing:.05em;padding:5px 14px;border-radius:99px;white-space:nowrap}
.plan .pname{font-weight:800;font-size:16px;letter-spacing:.02em}
.plan .price{font-size:44px;font-weight:800;letter-spacing:-.03em;margin:14px 0 2px}
.plan .price span{font-size:15px;color:var(--mut);font-weight:600}
.plan .pdesc{color:var(--mut);font-size:14.5px;margin:0 0 20px}
.plan ul{list-style:none;margin:0 0 26px;padding:0;display:grid;gap:11px;font-size:14.8px;color:var(--mut)}
.plan li{display:flex;gap:10px}.plan li svg{flex:none;margin-top:3px;color:var(--ok)}
.plan .btn{margin-top:auto;width:100%}
/* ---------- app / dashboard ---------- */
.app-shell{border:1px solid var(--line2);border-radius:24px;overflow:hidden;background:linear-gradient(180deg,#0c1529,#080e1b);box-shadow:var(--shadow)}
.app-bar{display:flex;align-items:center;gap:14px;padding:16px 24px;border-bottom:1px solid var(--line);background:rgba(13,21,38,.85);flex-wrap:wrap}
.app-bar .t{font-weight:800}
.app-bar .right{margin-left:auto;display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.app-grid{display:grid;grid-template-columns:380px 1fr;min-height:560px}
.side{border-right:1px solid var(--line);padding:24px;background:rgba(9,15,28,.65)}
.side h3,.main-pane h3{margin:0 0 6px;font-size:16.5px}
label.fl{display:block;font-size:13px;font-weight:700;color:var(--mut);margin:16px 0 7px}
input[type=email],input[type=password],input[type=text],textarea{width:100%;background:#0a1222;color:var(--ink);border:1px solid var(--line2);
  border-radius:12px;padding:12px 14px;font:inherit;font-size:15px;outline:none;transition:border-color .15s ease,box-shadow .15s ease}
input:focus,textarea:focus{border-color:var(--acc);box-shadow:0 0 0 3px rgba(91,140,255,.22)}
textarea{min-height:248px;resize:vertical;line-height:1.6}
.row{display:flex;gap:11px;flex-wrap:wrap;align-items:center}
.usage{margin-top:22px;border:1px solid var(--line);border-radius:14px;padding:16px;background:rgba(13,21,38,.7)}
.usage .u-head{display:flex;justify-content:space-between;font-size:13.5px;color:var(--mut);margin-bottom:9px}
.usage .u-head b{color:var(--ink)}
.u-bar{height:9px;border-radius:99px;background:#1a2745;overflow:hidden}
.u-bar i{display:block;height:100%;width:0;border-radius:99px;background:linear-gradient(90deg,var(--acc),var(--acc2));transition:width .6s ease}
.history{margin-top:24px}
.hist-item{display:flex;gap:12px;align-items:center;width:100%;text-align:left;background:rgba(13,21,38,.7);border:1px solid var(--line);
  border-radius:13px;padding:12px 14px;margin-top:10px;cursor:pointer;color:var(--ink);font:inherit;transition:border-color .15s ease}
.hist-item:hover{border-color:var(--acc)}
.hist-score{width:44px;height:44px;flex:none;border-radius:12px;display:grid;place-items:center;font-weight:800;font-size:16px}
.hist-score.crit{background:rgba(251,113,133,.15);color:var(--bad)}
.hist-score.high{background:rgba(251,191,36,.14);color:var(--warn)}
.hist-score.mod{background:rgba(91,140,255,.15);color:#93b4ff}
.hist-score.low{background:rgba(52,211,153,.14);color:var(--ok)}
.hist-item .ht{font-weight:700;font-size:14.5px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.hist-item .hm{font-size:12.5px;color:var(--dim)}
.main-pane{padding:24px}
.word-meta{display:flex;justify-content:space-between;font-size:13px;color:var(--dim);margin-top:8px}
.err{display:none;margin-top:16px;border:1px solid rgba(251,113,133,.45);background:rgba(251,113,133,.09);color:#fda4af;border-radius:12px;padding:13px 16px;font-size:14.5px}
.pipeline{display:none;margin-top:20px;border:1px solid var(--line);border-radius:16px;padding:20px;background:rgba(13,21,38,.7)}
.pipe-steps{display:grid;grid-template-columns:repeat(5,1fr);gap:10px;margin-top:14px}
.pipe-step{border:1px solid var(--line);border-radius:12px;padding:13px 10px;text-align:center;font-size:13px;font-weight:700;color:var(--dim);transition:all .3s ease}
.pipe-step .pd{width:9px;height:9px;border-radius:50%;background:#2a3a5f;margin:0 auto 8px;transition:all .3s ease}
.pipe-step.on{color:var(--ink);border-color:var(--acc)}
.pipe-step.on .pd{background:var(--cyan);box-shadow:0 0 12px var(--cyan)}
.pipe-step.done{color:var(--ok);border-color:rgba(52,211,153,.5)}
.pipe-step.done .pd{background:var(--ok);box-shadow:0 0 10px var(--ok)}
/* result */
#result{display:none;margin-top:26px}
.res-head{display:grid;grid-template-columns:auto 1fr;gap:30px;align-items:center;border:1px solid var(--line2);border-radius:20px;
  padding:28px;background:radial-gradient(520px 260px at 12% 0%,rgba(91,140,255,.16),transparent 65%),linear-gradient(180deg,var(--panel2),var(--panel))}
.res-title{font-size:22px;font-weight:800;letter-spacing:-.02em;margin:0 0 6px}
.res-meta{color:var(--mut);font-size:14.5px;margin:0 0 16px}
.kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}
.kpi{border:1px solid var(--line);border-radius:13px;padding:13px 15px;background:rgba(6,10,19,.5)}
.kpi b{display:block;font-size:21px;letter-spacing:-.02em}
.kpi span{font-size:12.5px;color:var(--mut)}
.res-grid{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:18px}
.panel{border:1px solid var(--line);border-radius:18px;padding:24px;background:linear-gradient(180deg,var(--panel2),var(--panel))}
.panel h3{margin:0 0 4px;font-size:17.5px}
.panel .sub{color:var(--mut);font-size:14px;margin:0 0 18px}
.sev-row{display:grid;grid-template-columns:86px 1fr 34px;gap:12px;align-items:center;margin:12px 0;font-size:14px}
.sev-bar{height:11px;border-radius:99px;background:#1a2745;overflow:hidden}
.sev-bar i{display:block;height:100%;border-radius:99px;transition:width .7s ease}
.fact{display:flex;justify-content:space-between;gap:16px;padding:11px 0;border-bottom:1px solid var(--line);font-size:14.5px}
.fact:last-child{border-bottom:0}
.fact .k{color:var(--mut);flex:none}.fact .v{text-align:right;font-weight:600;word-break:break-word}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chip{font-size:13px;font-weight:600;padding:6px 12px;border-radius:99px;border:1px solid var(--line2);background:rgba(6,10,19,.5);color:var(--mut)}
.chip.miss{border-color:rgba(251,191,36,.45);color:var(--warn);background:rgba(251,191,36,.07)}
.chip.have{border-color:rgba(52,211,153,.45);color:var(--ok);background:rgba(52,211,153,.07)}
.filters{display:flex;gap:9px;flex-wrap:wrap;margin:4px 0 18px}
.fbtn{border:1px solid var(--line2);background:rgba(6,10,19,.5);color:var(--mut);font:inherit;font-size:13.5px;font-weight:700;
  padding:8px 16px;border-radius:99px;cursor:pointer;transition:all .15s ease}
.fbtn:hover{color:var(--ink)}
.fbtn.active{background:linear-gradient(135deg,var(--acc),var(--acc2));color:#fff;border-color:transparent}
.findings{display:grid;grid-template-columns:1fr 1fr;gap:15px}
.finding{border:1px solid var(--line);border-left:4px solid var(--warn);border-radius:15px;padding:19px;background:rgba(9,15,28,.72)}
.finding.high{border-left-color:var(--bad)}
.finding.low{border-left-color:var(--ok)}
.finding .f-head{display:flex;justify-content:space-between;gap:10px;align-items:flex-start;margin-bottom:9px}
.finding h4{margin:0;font-size:16px;text-transform:capitalize}
.finding p{margin:0 0 11px;color:var(--mut);font-size:14.5px}
.evidence{border-left:3px solid var(--line2);padding:3px 0 3px 13px;color:#c4d2ee;font-size:13.8px;font-style:italic;margin:0 0 12px}
.negotiate{font-size:14.3px;background:rgba(91,140,255,.09);border:1px solid rgba(91,140,255,.28);border-radius:11px;padding:11px 13px}
.negotiate b{color:#a9c2ff}
.pts{font-size:12.5px;color:var(--dim);margin-top:11px}
.table-scroll{overflow-x:auto;margin:0 -6px;padding:0 6px}
table{width:100%;border-collapse:collapse;font-size:14.3px;min-width:560px}
th{text-align:left;color:var(--dim);font-size:12px;letter-spacing:.07em;text-transform:uppercase;padding:10px 9px;border-bottom:1px solid var(--line2)}
td{padding:13px 9px;border-bottom:1px solid var(--line);vertical-align:top}
tr:last-child td{border-bottom:0}
td .drop{color:var(--ok);font-weight:800}
.playbook{list-style:none;counter-reset:pb;margin:0;padding:0;display:grid;gap:0}
.playbook li{counter-increment:pb;display:flex;gap:15px;padding:15px 0;border-bottom:1px solid var(--line);font-size:15px;color:var(--mut)}
.playbook li:last-child{border-bottom:0}
.playbook li:before{content:counter(pb);flex:none;width:29px;height:29px;border-radius:9px;display:grid;place-items:center;
  font-size:13.5px;font-weight:800;color:#a9c2ff;background:rgba(91,140,255,.15);border:1px solid rgba(91,140,255,.35)}
.summary-clause{border:1px solid var(--line);border-radius:13px;padding:15px 17px;margin-top:11px;color:var(--mut);font-size:14.5px;background:rgba(9,15,28,.7)}
.disclaimer{margin-top:20px;font-size:13.5px;color:var(--dim);text-align:center}
footer{border-top:1px solid var(--line);padding:44px 0 52px;margin-top:20px;color:var(--dim);font-size:14px}
.foot-in{display:flex;justify-content:space-between;gap:22px;flex-wrap:wrap;align-items:center}
.reveal{opacity:0;transform:translateY(18px);transition:opacity .65s ease,transform .65s ease}
.reveal.in{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){.reveal{opacity:1;transform:none;transition:none}html{scroll-behavior:auto}}
@media(max-width:980px){
  .hero-grid,.showcase{grid-template-columns:1fr}
  .cards,.plans{grid-template-columns:1fr 1fr}
  .app-grid{grid-template-columns:1fr}
  .side{border-right:0;border-bottom:1px solid var(--line)}
  .agent-flow{flex-direction:column;gap:12px}.flow-arrow{transform:rotate(90deg);padding:0}
  .res-grid,.findings{grid-template-columns:1fr}
  .nav-links{display:none}
}
@media(max-width:620px){
  .wrap{padding:0 17px}
  .hero{padding:56px 0 52px}
  section.block{padding:56px 0}
  .cards,.plans,.stats{grid-template-columns:1fr}
  .stats{grid-template-columns:1fr 1fr}
  .kpis{grid-template-columns:1fr 1fr}
  .res-head{grid-template-columns:1fr;justify-items:center;text-align:center}
  .gauge-row{flex-direction:column}
  .pipe-steps{grid-template-columns:repeat(2,1fr)}
  .nav-right .pill{display:none}
  .nav-in{gap:14px}.logo{font-size:18px}
  .btn{width:auto}
  .hero-cta .btn{flex:1}
}
</style>
</head>
<body>

<nav><div class="wrap nav-in">
  <a class="logo" href="#top" aria-label="ClauseGuard home">
    <span class="logo-mark"><svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l7 3v5c0 4.6-3 8.4-7 10-4-1.6-7-5.4-7-10V6z"/><path d="M9 12l2 2 4-4.5"/></svg></span>
    <span>Clause<span>Guard</span></span>
  </a>
  <div class="nav-links">
    <a href="#agents">Agents</a><a href="#simulator">Simulator</a><a href="#pricing">Pricing</a><a href="#workspace">Workspace</a>
  </div>
  <div class="nav-right">
    <span class="pill"><span class="dot"></span>Live demo</span>
    <a class="btn small" href="#workspace">Analyse a contract</a>
  </div>
</div></nav>

<header class="hero" id="top"><div class="wrap">
  <div class="hero-grid">
    <div>
      <span class="eyebrow">Multi-agent contract intelligence</span>
      <h1>Know the risk <span class="grad">before you sign.</span></h1>
      <p class="lead">Paste a contract and five specialised agents extract the facts, flag risky clauses with quoted evidence, check for missing protections, and rank exactly which fix drops your risk score the most.</p>
      <div class="hero-cta">
        <a class="btn" href="#workspace">Run a free review
          <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>
        <a class="btn ghost" href="#simulator">See the simulator</a>
      </div>
      <p class="hero-note">Demo account is pre-filled in the workspace. No API key, no card, runs fully offline.</p>
    </div>
    <div class="preview" aria-label="Sample ClauseGuard report preview">
      <div class="preview-head"><span class="t">SaaS Services Agreement</span><span class="tag crit">Critical risk</span></div>
      <div class="gauge-row">
        <div class="gauge" id="heroGauge"></div>
        <div class="mini-findings">
          <div class="mini"><b>Unlimited liability</b><span class="drop">fix: −29 pts</span></div>
          <div class="mini"><b>Broad data use</b><span class="drop">fix: −20 pts</span></div>
          <div class="mini"><b>One-sided indemnity</b><span class="drop">fix: −20 pts</span></div>
          <div class="mini"><b>IP assignment</b><span class="drop">fix: −18 pts</span></div>
        </div>
      </div>
      <div class="preview-foot"><span>Win the top 3 fixes</span><span><b>100 → 88</b> headline score</span><span>All fixes: <b>16 · Low</b></span></div>
    </div>
  </div>
  <div class="stats">
    <div class="stat"><b>5</b><span>specialised review agents</span></div>
    <div class="stat"><b>12</b><span>risky-clause patterns</span></div>
    <div class="stat"><b>8</b><span>standard protections checked</span></div>
    <div class="stat"><b>0</b><span>dependencies or API keys</span></div>
  </div>
</div></header>

<section class="block" id="agents"><div class="wrap">
  <div class="sec-head reveal">
    <span class="kicker">The agent pipeline</span>
    <h2>Five agents. One evidence-backed report.</h2>
    <p>Each agent has a single job, and every finding quotes the exact clause it came from — so you can verify the report against the contract in seconds.</p>
  </div>
  <div class="agent-flow reveal">
    <div class="card"><span class="step">Agent 01</span><div class="icon"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/></svg></div>
      <h3>Extractor</h3><p>Pulls out clauses, parties, dates, amounts and obligations so the key facts are never buried.</p></div>
    <div class="flow-arrow"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg></div>
    <div class="card"><span class="step">Agent 02</span><div class="icon"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l7 3v5c0 4.6-3 8.4-7 10-4-1.6-7-5.4-7-10V6z"/><path d="M12 8v5M12 16.5v.5"/></svg></div>
      <h3>Risk</h3><p>Detects 12 risky-clause patterns — unlimited liability, auto-renewal, data use and more — with severity and evidence.</p></div>
    <div class="flow-arrow"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg></div>
    <div class="card"><span class="step">Agent 03</span><div class="icon"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 6h11M9 12h11M9 18h11"/><path d="M4 5l1 1 2-2M4 11l1 1 2-2M4 17l1 1 2-2"/></svg></div>
      <h3>Compliance</h3><p>Checks the contract against eight standard protections and names exactly what is missing.</p></div>
    <div class="flow-arrow"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg></div>
    <div class="card"><span class="step">Agent 04</span><div class="icon"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 3h9l4 4v14H6z"/><path d="M9 12h7M9 16h5"/></svg></div>
      <h3>Summary</h3><p>Builds an extractive summary and a prioritised negotiation playbook you can take into the call.</p></div>
    <div class="flow-arrow"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg></div>
    <div class="card"><span class="step">Agent 05</span><div class="icon"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 20V10M10 20V4M16 20v-8M22 20H2"/></svg></div>
      <h3>Simulator</h3><p>Re-scores the contract as if each clause were fixed, ranked by how much risk each win removes.</p></div>
  </div>
</div></section>

<section class="block" id="simulator" style="padding-top:10px"><div class="wrap">
  <div class="showcase">
    <div class="reveal">
      <span class="kicker">Negotiation Impact Simulator</span>
      <h2 style="font-size:clamp(28px,3.6vw,40px);letter-spacing:-.025em;line-height:1.12;margin:14px 0 12px">Most tools list warnings. ClauseGuard prices every fix.</h2>
      <p class="mut" style="font-size:16.5px;margin:0">Negotiating capital is limited. The simulator answers the question that matters — <b style="color:var(--ink)">what do I gain if I win this point?</b> — by re-scoring the contract with each clause fixed the recommended way.</p>
      <ul class="checks">
        <li><svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12.5l5 5L20 6.5"/></svg><span><b>Ranked by impact</b> — fight for the highest-value clause first, not the first warning on the list.</span></li>
        <li><svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12.5l5 5L20 6.5"/></svg><span><b>Protection gains included</b> — capping liability also restores a liability cap, and the projection credits both.</span></li>
        <li><svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12.5l5 5L20 6.5"/></svg><span><b>Top-3 projection</b> — see the combined score if you win your three biggest points.</span></li>
        <li><svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12.5l5 5L20 6.5"/></svg><span><b>Numbers reconcile</b> — projections reuse the report's own scoring model, raw burn-down included.</span></li>
      </ul>
    </div>
    <div class="sim-panel reveal" aria-label="Simulator example on the sample contract">
      <div class="row" style="justify-content:space-between"><b>Sample contract — fix ranking</b><span class="tag crit">100 · Critical</span></div>
      <div class="sim-row"><span class="rank">1</span><div><div class="name">Unlimited liability</div><div class="sub">also restores liability cap</div><div class="sim-bar"><i style="width:100%"></i></div></div>
        <div class="sim-score">raw 157 → <b>128</b><br><span class="drop">−29 pts</span></div></div>
      <div class="sim-row"><span class="rank">2</span><div><div class="name">Broad data use</div><div class="sub">also restores data protection</div><div class="sim-bar"><i style="width:69%"></i></div></div>
        <div class="sim-score">raw 157 → <b>137</b><br><span class="drop">−20 pts</span></div></div>
      <div class="sim-row"><span class="rank">3</span><div><div class="name">One-sided indemnity</div><div class="sub">make mutual, third-party only</div><div class="sim-bar"><i style="width:69%"></i></div></div>
        <div class="sim-score">raw 157 → <b>137</b><br><span class="drop">−20 pts</span></div></div>
      <div class="top3">Win the top 3 and the headline score falls <b>100 → 88</b>. Fix every finding and the projection is <b>16 · Low</b>.</div>
    </div>
  </div>
</div></section>

<section class="block" id="workspace" style="padding-top:10px"><div class="wrap">
  <div class="sec-head reveal">
    <span class="kicker">Workspace</span>
    <h2>Review a contract now</h2>
    <p>Sign in with the pre-filled demo account, load the sample contract, or paste your own. Reports are saved to your history with plan usage tracked server-side.</p>
  </div>

  <div class="app-shell reveal">
    <div class="app-bar">
      <span class="t">ClauseGuard Workspace</span>
      <span class="pill" id="planPill">Free plan</span>
      <div class="right"><span id="who" class="mut" style="font-size:14px"></span>
      <span class="pill" id="usagePill">Not signed in</span></div>
    </div>
    <div class="app-grid">
      <aside class="side">
        <h3>Account</h3>
        <p class="mut" style="margin:0;font-size:14px">Demo credentials are pre-filled. Create your own account to keep a private history.</p>
        <label class="fl" for="email">Email</label>
        <input id="email" type="email" autocomplete="email" value="demo@clauseguard.app">
        <label class="fl" for="password">Password</label>
        <input id="password" type="password" autocomplete="current-password" value="demo12345">
        <div class="row" style="margin-top:18px">
          <button class="btn small" onclick="auth('/api/login')">Log in</button>
          <button class="btn ghost small" onclick="auth('/api/signup')">Create account</button>
        </div>
        <div class="usage">
          <div class="u-head"><span>Monthly analyses</span><b id="usageText">—</b></div>
          <div class="u-bar"><i id="usageBar"></i></div>
          <p class="dim" style="font-size:13px;margin:10px 0 0">Limits are enforced server-side. Free includes 5 analyses per month.</p>
        </div>
        <div class="history">
          <h3>Recent analyses</h3>
          <div id="history" class="mut" style="font-size:14.5px;margin-top:8px">Log in to see your history.</div>
        </div>
      </aside>

      <div class="main-pane">
        <h3>Analyse a contract</h3>
        <p class="mut" style="margin:0;font-size:14px">Minimum 20 words. The five agents run in sequence and return a scored report.</p>
        <label class="fl" for="title">Contract title</label>
        <input id="title" type="text" placeholder="e.g. SaaS Services Agreement">
        <label class="fl" for="text">Contract text</label>
        <textarea id="text" placeholder="Paste the full contract text here..."></textarea>
        <div class="word-meta"><span id="wordCount">0 words</span><span>Evidence quotes are taken verbatim from your text</span></div>
        <div class="row" style="margin-top:18px">
          <button class="btn" id="analyzeBtn" onclick="analyze()">Run multi-agent review</button>
          <button class="btn ghost" onclick="sample()">Load sample contract</button>
        </div>
        <div class="err" id="err" role="alert"></div>
        <div class="pipeline" id="pipeline">
          <b style="font-size:15px">Agents at work</b>
          <div class="pipe-steps">
            <div class="pipe-step" data-step="0"><div class="pd"></div>Extractor</div>
            <div class="pipe-step" data-step="1"><div class="pd"></div>Risk</div>
            <div class="pipe-step" data-step="2"><div class="pd"></div>Compliance</div>
            <div class="pipe-step" data-step="3"><div class="pd"></div>Summary</div>
            <div class="pipe-step" data-step="4"><div class="pd"></div>Simulator</div>
          </div>
        </div>
      </div>
    </div>
  </div>

  <div id="result" aria-live="polite"></div>
</div></section>

<section class="block" id="pricing" style="padding-top:10px"><div class="wrap">
  <div class="sec-head center reveal">
    <span class="kicker">Pricing</span>
    <h2>Start free. Scale when the contracts do.</h2>
    <p>Every plan includes the full five-agent pipeline, evidence-backed findings and the Negotiation Impact Simulator.</p>
  </div>
  <div class="plans">
    <div class="card plan reveal">
      <span class="pname">Free</span>
      <div class="price">$0<span> / month</span></div>
      <p class="pdesc">For freelancers reviewing the occasional client contract.</p>
      <ul>
        <li><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M4 12.5l5 5L20 6.5"/></svg>5 analyses per month</li>
        <li><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M4 12.5l5 5L20 6.5"/></svg>1 seat, private workspace</li>
        <li><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M4 12.5l5 5L20 6.5"/></svg>Full simulator and playbook</li>
        <li><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M4 12.5l5 5L20 6.5"/></svg>Analysis history</li>
      </ul>
      <a class="btn ghost" href="#workspace">Start free</a>
    </div>
    <div class="card plan pop reveal">
      <span class="pop-badge">Most popular</span>
      <span class="pname">Pro</span>
      <div class="price">$12<span> / month</span></div>
      <p class="pdesc">For founders and consultants who sign contracts every week.</p>
      <ul>
        <li><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M4 12.5l5 5L20 6.5"/></svg>200 analyses per month</li>
        <li><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M4 12.5l5 5L20 6.5"/></svg>Up to 10 seats</li>
        <li><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M4 12.5l5 5L20 6.5"/></svg>Everything in Free</li>
        <li><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M4 12.5l5 5L20 6.5"/></svg>Audit log and usage metering</li>
      </ul>
      <a class="btn" href="#workspace">Try the workspace</a>
    </div>
    <div class="card plan reveal">
      <span class="pname">Team</span>
      <div class="price">$39<span> / month</span></div>
      <p class="pdesc">For legal operations teams standardising contract review.</p>
      <ul>
        <li><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M4 12.5l5 5L20 6.5"/></svg>2,000 analyses per month</li>
        <li><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M4 12.5l5 5L20 6.5"/></svg>Up to 50 seats</li>
        <li><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M4 12.5l5 5L20 6.5"/></svg>Everything in Pro</li>
        <li><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M4 12.5l5 5L20 6.5"/></svg>Priority roadmap access</li>
      </ul>
      <a class="btn ghost" href="#workspace">Explore the demo</a>
    </div>
  </div>
  <p class="dim" style="text-align:center;font-size:13.5px;margin-top:24px">Demo deployment: plan limits are enforced in the product; billing is not enabled in this demo.</p>
</div></section>

<footer><div class="wrap foot-in">
  <a class="logo" href="#top" style="font-size:17px">
    <span class="logo-mark" style="width:30px;height:30px;border-radius:8px"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l7 3v5c0 4.6-3 8.4-7 10-4-1.6-7-5.4-7-10V6z"/><path d="M9 12l2 2 4-4.5"/></svg></span>
    <span>Clause<span>Guard</span></span></a>
  <span>Multi-agent contract risk copilot · Offline demo · Zero dependencies</span>
  <span>ClauseGuard is a review aid, not legal advice.</span>
</div></footer>

<script>
let token = localStorage.getItem('cg_token') || '';
let currentReport = null, currentTitle = '', activeFilter = 'all';
const $ = id => document.getElementById(id);
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const pretty = s => esc(String(s || '').replaceAll('_', ' '));
const gradeClass = g => ({Critical:'crit', High:'high', Moderate:'mod', Low:'low'}[g] || 'mod');
const sevTag = s => ({high:'crit', medium:'high', low:'low'}[s] || 'med');
const sevColor = s => ({high:'var(--bad)', medium:'var(--warn)', low:'var(--ok)'}[s] || 'var(--acc)');

function gaugeSVG(score, grade, size) {
  const r = 74, c = Math.PI * r, filled = c * Math.max(0, Math.min(100, score)) / 100;
  const color = score >= 75 ? '#fb7185' : score >= 50 ? '#fbbf24' : score >= 25 ? '#5b8cff' : '#34d399';
  return `<svg viewBox="0 0 180 104" width="${size}" role="img" aria-label="Risk score ${score} of 100, ${esc(grade)}">
    <defs><linearGradient id="gg${score}${size}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#34d399"/><stop offset=".5" stop-color="#fbbf24"/><stop offset="1" stop-color="#fb7185"/>
    </linearGradient></defs>
    <path d="M16 96 A74 74 0 0 1 164 96" fill="none" stroke="#1a2745" stroke-width="15" stroke-linecap="round"/>
    <path d="M16 96 A74 74 0 0 1 164 96" fill="none" stroke="url(#gg${score}${size})" stroke-width="15" stroke-linecap="round"
      stroke-dasharray="${filled.toFixed(1)} ${c.toFixed(1)}" style="filter:drop-shadow(0 0 9px ${color}66)"/>
  </svg>
  <div class="num"><b>${score}</b><span>risk score · ${esc(grade)}</span></div>`;
}
$('heroGauge').innerHTML = gaugeSVG(100, 'Critical', 168);

async function api(path, opts = {}) {
  const r = await fetch(path, {headers: {'Content-Type': 'application/json', Authorization: 'Bearer ' + token}, ...opts});
  const d = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(d.error || ('Request failed (' + r.status + ')'));
  return d;
}
function showErr(msg) { const e = $('err'); e.textContent = msg || ''; e.style.display = msg ? 'block' : 'none'; }

async function auth(path) {
  showErr('');
  try {
    const d = await api(path, {method: 'POST', body: JSON.stringify({email: $('email').value, password: $('password').value})});
    token = d.token; localStorage.setItem('cg_token', token);
    await me();
  } catch (e) { showErr(e.message); }
}

async function me() {
  if (!token) return;
  try {
    const d = await api('/api/me');
    $('who').textContent = d.email;
    $('planPill').textContent = d.plan[0].toUpperCase() + d.plan.slice(1) + ' plan';
    $('usagePill').textContent = d.usage + ' / ' + d.limit + ' analyses';
    $('usageText').textContent = d.usage + ' of ' + d.limit + ' used';
    $('usageBar').style.width = Math.min(100, d.limit ? d.usage / d.limit * 100 : 0) + '%';
    $('history').innerHTML = d.analyses.length ? d.analyses.map(a => `
      <button class="hist-item" onclick="loadAnalysis(${a.id})">
        <span class="hist-score ${gradeClass(a.grade)}">${a.risk_score}</span>
        <span style="min-width:0"><span class="ht">${esc(a.title)}</span><br>
        <span class="hm">#${a.id} · ${esc(a.grade)} · ${new Date(a.created * 1000).toLocaleDateString()}</span></span>
      </button>`).join('') : 'No analyses yet. Run your first review.';
  } catch (e) { /* stale token: stay signed out quietly */ }
}

async function loadAnalysis(id) {
  showErr('');
  try {
    const d = await api('/api/analyses/' + id);
    currentTitle = d.title;
    render(d.report);
    $('result').scrollIntoView({behavior: 'smooth', block: 'start'});
  } catch (e) { showErr(e.message); }
}

function sample() {
  $('title').value = 'SaaS Services Agreement (sample)';
  $('text').value = `This Services Agreement is between Acme Technologies Ltd and Client Company Inc dated 12 Jan 2026. The Provider shall deliver software services for USD 12,000 payable within 30 days. This agreement will automatically renew for successive 12 month terms. The Provider may terminate this agreement at any time without cause in its sole discretion. The Client agrees to indemnify the Provider against all claims losses and damages arising from use of the service, and the Client accepts unlimited liability for all losses. All intellectual property and work product created shall be assigned to and be the property of the Provider. The Provider may increase the fees at any time without notice and may use customer data and share personal data with third parties for marketing for any purpose. The service is provided as is and the Provider disclaims all warranties. Any dispute shall be resolved by binding arbitration and the Client waives jury trial rights.`;
  updateWords();
}
function updateWords() {
  const n = $('text').value.trim() ? $('text').value.trim().split(/\s+/).length : 0;
  $('wordCount').textContent = n + ' words' + (n && n < 20 ? ' · minimum 20' : '');
}
$('text').addEventListener('input', updateWords);

async function analyze() {
  showErr('');
  if (!token) { showErr('Log in first — the demo account is pre-filled on the left.'); return; }
  const btn = $('analyzeBtn'), pipe = $('pipeline');
  const steps = [...document.querySelectorAll('.pipe-step')];
  btn.disabled = true; btn.textContent = 'Agents reviewing...';
  pipe.style.display = 'block';
  steps.forEach(s => s.className = 'pipe-step');
  let i = 0;
  const tick = setInterval(() => {
    if (i > 0) steps[i - 1].className = 'pipe-step done';
    if (i < steps.length) steps[i].className = 'pipe-step on';
    i++;
  }, 420);
  try {
    const d = await api('/api/analyze', {method: 'POST',
      body: JSON.stringify({title: $('title').value, text: $('text').value})});
    currentTitle = $('title').value || 'Untitled contract';
    clearInterval(tick);
    steps.forEach(s => s.className = 'pipe-step done');
    setTimeout(() => { pipe.style.display = 'none'; }, 650);
    render(d.report);
    me();
    setTimeout(() => $('result').scrollIntoView({behavior: 'smooth', block: 'start'}), 120);
  } catch (e) {
    clearInterval(tick); pipe.style.display = 'none'; showErr(e.message);
  } finally {
    btn.disabled = false; btn.textContent = 'Run multi-agent review';
  }
}

function setFilter(f) {
  activeFilter = f;
  document.querySelectorAll('.fbtn').forEach(b => b.classList.toggle('active', b.dataset.f === f));
  if (currentReport) $('findingsGrid').innerHTML = findingsHTML(currentReport);
}
function findingsHTML(r) {
  const list = r.findings.filter(f => activeFilter === 'all' || f.severity === activeFilter);
  if (!list.length) return '<p class="mut">No findings at this severity.</p>';
  return list.map(f => `
    <article class="finding ${esc(f.severity)}">
      <div class="f-head"><h4>${pretty(f.rule)}</h4><span class="tag ${sevTag(f.severity)}">${esc(f.severity)}</span></div>
      <p>${esc(f.explanation)}</p>
      <p class="evidence">&ldquo;${esc(f.evidence)}&rdquo;</p>
      <div class="negotiate"><b>Negotiate:</b> ${esc(f.recommendation)}</div>
      <div class="pts">Clause ${f.clause_index + 1} · adds ${f.points} risk points</div>
    </article>`).join('');
}

function simulatorHTML(r) {
  const s = r.negotiation_simulator;
  if (!s || !s.scenarios.length)
    return '<p class="mut">No risky clauses found, so there is nothing to simulate. This contract already scores in the safe range.</p>';
  const maxPts = Math.max(...s.scenarios.map(x => x.points_removed), 1);
  const bars = s.scenarios.map(x => `
    <div class="sim-row"><span class="rank">${x.rank}</span>
      <div><div class="name" style="text-transform:capitalize">${pretty(x.rule)}</div>
      <div class="sub">${x.protection_gained ? 'also restores ' + pretty(x.protection_gained) : esc(x.recommendation || '')}</div>
      <div class="sim-bar"><i style="width:${Math.round(x.points_removed / maxPts * 100)}%"></i></div></div>
      <div class="sim-score">${s.current_score} → <b>${x.score_if_fixed}</b> (${esc(x.grade_if_fixed)})<br>
      <span class="drop">−${x.score_drop} pts</span>${s.score_capped ? `<br><span class="dim">raw ${s.raw_score} → ${x.raw_score_if_fixed}</span>` : ''}</div>
    </div>`).join('');
  const top = s.top_3 ? `<div class="top3"><b>Win the top ${s.top_3.rules.length}:</b>
    ${s.top_3.rules.map(x => pretty(x)).join(' + ')}<br>
    Score ${s.current_score} (${esc(s.current_grade)}) → <b>${s.top_3.score_if_fixed} (${esc(s.top_3.grade_if_fixed)})</b>
    <span class="drop" style="color:var(--ok);font-weight:800">−${s.top_3.score_drop}</span>
    ${s.score_capped ? `<span class="mut">· raw risk ${s.raw_score} → ${s.top_3.raw_score_if_fixed} points</span>` : ''}
    ${s.all_fixes ? `<br>Fix every finding: <b>${s.all_fixes.score_if_fixed} (${esc(s.all_fixes.grade_if_fixed)})</b>` : ''}</div>` : '';
  const rows = s.scenarios.map(x => `<tr>
      <td>${x.rank}</td>
      <td><b style="text-transform:capitalize">${pretty(x.rule)}</b>${x.protection_gained ? `<br><span class="dim">also adds ${pretty(x.protection_gained)}</span>` : ''}</td>
      <td>${s.current_score} → <b>${x.score_if_fixed}</b> (${esc(x.grade_if_fixed)})</td>
      <td><span class="drop">−${x.score_drop}</span>${s.score_capped ? `<br><span class="dim">raw ${s.raw_score} → ${x.raw_score_if_fixed}</span>` : ''}</td>
      <td>${x.grade_change ? esc(x.grade_change.replace('->', '→')) : '—'}</td>
    </tr>`).join('');
  return `<p class="sub">${esc(s.summary)}</p>${bars}${top}
    <div class="table-scroll" style="margin-top:22px"><table>
      <thead><tr><th>#</th><th>Fix this clause</th><th>Score if fixed</th><th>Drop</th><th>Grade change</th></tr></thead>
      <tbody>${rows}</tbody></table></div>`;
}

function render(r) {
  currentReport = r; activeFilter = 'all';
  const counts = {high: 0, medium: 0, low: 0};
  r.findings.forEach(f => { if (counts[f.severity] !== undefined) counts[f.severity]++; });
  const maxSev = Math.max(counts.high, counts.medium, counts.low, 1);
  const sevRows = ['high', 'medium', 'low'].map(s => `
    <div class="sev-row"><span style="text-transform:capitalize">${s}</span>
      <div class="sev-bar"><i style="width:${counts[s] / maxSev * 100}%;background:${sevColor(s)}"></i></div>
      <b>${counts[s]}</b></div>`).join('');
  const facts = [
    ['Parties', r.parties.join(', ') || '—'],
    ['Amounts', r.amounts.join(', ') || '—'],
    ['Dates', r.dates.join(', ') || '—'],
    ['Obligations found', String((r.obligations || []).length)],
    ['Protections present', r.protections_present.length + ' of ' + (r.protections_present.length + r.protections_missing.length)],
  ].map(([k, v]) => `<div class="fact"><span class="k">${k}</span><span class="v">${esc(v)}</span></div>`).join('');

  $('result').style.display = 'block';
  $('result').innerHTML = `
  <div class="res-head">
    <div class="gauge" style="width:196px">${gaugeSVG(r.risk_score, r.grade, 196)}</div>
    <div>
      <p class="res-title">${esc(currentTitle || 'Contract report')}</p>
      <p class="res-meta">Five-agent review complete. Findings are quoted from your contract text; the simulator ranks each fix by the risk it removes.</p>
      <div class="kpis">
        <div class="kpi"><b>${r.findings.length}</b><span>risk findings</span></div>
        <div class="kpi"><b>${counts.high}</b><span>high severity</span></div>
        <div class="kpi"><b>${r.protections_missing.length}</b><span>missing protections</span></div>
        <div class="kpi"><b>${r.clause_count}</b><span>clauses · ${r.word_count} words</span></div>
      </div>
    </div>
  </div>

  <div class="res-grid">
    <div class="panel"><h3>Severity breakdown</h3><p class="sub">Where the risk is concentrated.</p>${sevRows}
      <p class="mut" style="font-size:14px;margin:16px 0 0">${counts.high
        ? 'Start with the high-severity clauses — the simulator below shows which one is worth the most.'
        : 'No high-severity clauses detected in this contract.'}</p></div>
    <div class="panel"><h3>Extracted facts</h3><p class="sub">Pulled from the contract by the Extractor agent.</p>${facts}</div>
  </div>

  <div class="panel" style="margin-top:18px">
    <h3>Findings (${r.findings.length})</h3>
    <p class="sub">Every finding quotes its evidence clause and gives a concrete negotiation ask.</p>
    <div class="filters">
      <button class="fbtn active" data-f="all" onclick="setFilter('all')">All</button>
      <button class="fbtn" data-f="high" onclick="setFilter('high')">High (${counts.high})</button>
      <button class="fbtn" data-f="medium" onclick="setFilter('medium')">Medium (${counts.medium})</button>
      <button class="fbtn" data-f="low" onclick="setFilter('low')">Low (${counts.low})</button>
    </div>
    <div class="findings" id="findingsGrid">${findingsHTML(r)}</div>
  </div>

  <div class="panel" style="margin-top:18px">
    <h3>Negotiation Impact Simulator</h3>
    ${simulatorHTML(r)}
  </div>

  <div class="res-grid">
    <div class="panel"><h3>Protections check</h3><p class="sub">Standard protections present vs missing.</p>
      <p class="dim" style="font-size:13px;font-weight:700;margin:0 0 9px">MISSING</p>
      <div class="chips">${r.protections_missing.length
        ? r.protections_missing.map(p => `<span class="chip miss">${pretty(p)}</span>`).join('')
        : '<span class="chip have">None missing</span>'}</div>
      <p class="dim" style="font-size:13px;font-weight:700;margin:20px 0 9px">PRESENT</p>
      <div class="chips">${r.protections_present.length
        ? r.protections_present.map(p => `<span class="chip have">${pretty(p)}</span>`).join('')
        : '<span class="chip">None detected</span>'}</div>
    </div>
    <div class="panel"><h3>Negotiation playbook</h3><p class="sub">Prioritised asks, highest impact first.</p>
      ${r.playbook.length ? `<ol class="playbook">${r.playbook.map(p => `<li><span>${esc(p)}</span></li>`).join('')}</ol>`
        : '<p class="mut">No negotiation steps needed for this contract.</p>'}
    </div>
  </div>

  ${(r.summary || []).length ? `<div class="panel" style="margin-top:18px"><h3>Key clauses</h3>
    <p class="sub">The clauses carrying the most risk, selected by the Summary agent.</p>
    ${r.summary.map(c => `<div class="summary-clause">${esc(c)}</div>`).join('')}</div>` : ''}

  <p class="disclaimer">ClauseGuard is a contract review aid, not legal advice. Verify findings against the signed document.</p>`;
}

const io = new IntersectionObserver(es => es.forEach(e => {
  if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
}), {threshold: .12});
document.querySelectorAll('.reveal').forEach(el => io.observe(el));
updateWords();
me();
</script>
</body>
</html>
"""
