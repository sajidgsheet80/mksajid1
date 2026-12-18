HTML = r"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Tally pocket books</title>
<style>
:root{--bg:#eef3ef;--card:#fff;--ink:#17233f;--mut:#5d6b7e;--line:#d5e0d9;--in:#0c7a55;--out:#b23a48;color-scheme:light dark}
@media(prefers-color-scheme:dark){:root{--bg:#0f1626;--card:#19223a;--ink:#e8eefc;--mut:#9aa8c2;--line:#2b3854;--in:#4cc99a;--out:#f08a96}}
*{box-sizing:border-box}body{margin:0 auto;max-width:520px;background:var(--bg);color:var(--ink);font:15px/1.45 system-ui,sans-serif;padding-bottom:76px;font-variant-numeric:tabular-nums}
header{position:sticky;top:0;background:var(--bg);padding:12px;border-bottom:2px solid var(--ink)}
select,input,button{font:inherit;color:inherit;background:var(--card);border:1px solid var(--line);border-radius:8px;padding:8px}
.f{display:flex;gap:6px;margin-top:6px}.f>*{flex:1;min-width:0}main{padding:12px}h2{font-size:17px;margin:18px 0 6px}
.k{display:grid;grid-template-columns:1fr 1fr;gap:8px}.k div,.box{background:var(--card);border-radius:10px;padding:10px}.k b{display:block;font-size:19px}small{color:var(--mut)}
.r{display:flex;justify-content:space-between;gap:10px;padding:9px 0;border-bottom:1px solid var(--line)}.r span:last-child{text-align:right;white-space:nowrap}
.bar{height:6px;background:var(--in);border-radius:3px;margin-top:3px}.in{color:var(--in)}.out{color:var(--out)}
nav{position:fixed;bottom:0;left:0;right:0;max-width:520px;margin:auto;display:flex;background:var(--card);border-top:1px solid var(--line)}
nav button{flex:1;border:0;padding:16px 0}nav .on{font-weight:700;box-shadow:inset 0 3px var(--ink)}
.menu button{width:100%;text-align:left;margin-bottom:6px}
.vgrid{display:grid;grid-template-columns:1fr 1fr;gap:9px}
.vcard{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:11px;min-width:0;overflow:hidden}
.vcard h2{margin:0 0 8px;font-size:14px}
.vcard.wide{grid-column:1/-1}
.vcard svg{display:block;width:100%;height:auto;overflow:visible}
.vlegend{display:flex;flex-wrap:wrap;gap:8px;font-size:11px;color:var(--mut);margin-top:7px}
.vlegend span{display:flex;align-items:center;gap:4px}
.dot{width:8px;height:8px;border-radius:50%;display:inline-block}
.vempty{color:var(--mut);font-size:12px;padding:18px 4px;text-align:center}
.vmetric{font-size:20px;font-weight:750;margin:2px 0}
.vsub{font-size:11px;color:var(--mut)}
@media(max-width:370px){.vgrid{grid-template-columns:1fr}.vcard.wide{grid-column:auto}}
body.wide{max-width:1200px}body.wide nav{max-width:1200px}
#sync{font-size:12px;color:var(--mut);margin-top:6px;display:flex;justify-content:space-between;align-items:center;gap:8px}#sync button{padding:3px 10px}
.pbi{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.pt,.pp{background:var(--card);border:1px solid var(--line);border-radius:4px;padding:12px;min-width:0}
.pt{border-top:4px solid #e8a800}.pt.bad{border-top-color:var(--out)}.pt.good{border-top-color:var(--in)}
.pt b{display:block;font-size:26px;margin:4px 0}.pt small{display:block}
.pp{grid-column:1/-1}.pp h2{margin:0 0 10px;font-size:15px}.pp svg{width:100%;height:auto}
.al{border-left:4px solid var(--line);padding:6px 0 6px 10px;margin-bottom:10px}.al.High{border-color:var(--out)}.al.Medium{border-color:#e8a800}
.al div{display:flex;justify-content:space-between;gap:8px}.al strong{white-space:nowrap}.al p{margin:4px 0}
.scroll{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:13px}th,td{text-align:right;padding:6px 4px;border-bottom:1px solid var(--line)}th:first-child,td:first-child{text-align:left}
ol{padding-left:20px;margin:0}li{margin-bottom:10px}
@media(min-width:850px){.pbi{grid-template-columns:repeat(6,1fr)}.pp{grid-column:span 2}.pp.two{grid-column:span 4}.pp.three{grid-column:1/-1}}
</style>
<header><div class="f"><input id="url" placeholder="Tally URL, e.g. http://localhost:9000" aria-label="Tally URL" inputmode="url" autocapitalize="off" spellcheck="false"><button id="save" style="flex:0 0 auto">Save</button></div><select id="co" aria-label="Company" style="margin-top:6px;width:100%"></select><div class="f"><input type="date" id="from" aria-label="From"><input type="date" id="to" aria-label="To"><button id="go">Load</button></div><div id="sync"><span id="st">Starting…</span><button id="now">Sync now</button></div></header>
<main id="m">Connecting to Tally…</main><nav id="nav"></nav>
<script>
const $=i=>document.getElementById(i),esc=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const inr=n=>'₹'+Math.round(Math.abs(n)).toLocaleString('en-IN'),drcr=n=>inr(n)+(n<0?' Dr':' Cr');
const num=s=>parseFloat(String(s).replace(/,/g,'').match(/-?\d+(\.\d+)?/)?.[0]||0);
const sum=(a,f)=>a.reduce((t,x)=>t+f(x),0),iso=d=>new Date(d-d.getTimezoneOffset()*6e4).toISOString().slice(0,10);
let D,tab='Home',report,q='';
const now=new Date();$('from').value=(now.getFullYear()-(now.getMonth()<3))+'-04-01';$('to').value=iso(now);

async function load(quiet){
 if(!quiet)$('m').textContent='Reading your books…';
 try{
  const r=await fetch('/api/data?'+new URLSearchParams({co:$('co').value,from:$('from').value,to:$('to').value}));
  if(!r.ok)throw Error(await r.text());
  const d=await r.json();
  $('co').innerHTML=d.companies.map(c=>`<option ${c==d.co?'selected':''}>${esc(c)}</option>`).join('');
  D=d;showStatus(d.status);
  if(quiet&&report&&tab=='Reports')table();else draw();
 }catch(e){if(quiet)return;D=null;$('m').innerHTML=`<div class="box out">${esc(e.message)}</div><p>Check that Tally is open with a company loaded, and that its HTTP server is enabled on port 9000. Then tap Load.</p>`}
}
function showStatus(s){
 const l=s.log[0];
 $('st').textContent=s.error?'Tally offline, showing saved data':`Live. ${s.total} vouchers. Checked ${s.checked}`+(l?`. Last transfer: ${l.added} new, ${l.changed} edited, ${l.deleted} deleted`:'');
 $('st').title=s.error;
}
async function poll(){
 try{
  if(D){const s=await (await fetch('/api/status?'+new URLSearchParams({co:D.co}))).json();showStatus(s);if(s.revision!=D.status.revision)await load(true)}
 }catch(e){$('st').textContent='Server not reachable'}
 setTimeout(poll,5000);
}
const under=(p,root)=>{for(let i=0;i<12&&p;i++){if(p==root)return true;p=D.groups.find(x=>x.n==p)?.p}return false};
const inGroup=(...r)=>D.ledgers.filter(l=>r.some(x=>under(l.p,x)));
const day=d=>d?d.slice(6)+'/'+d.slice(4,6)+'/'+d.slice(0,4):'';
const vt=t=>D.vouchers.filter(v=>v.base==t);
const row=(a,b,sub,c='')=>({a,b,sub,c});
const list=(rows,bars)=>{const max=Math.max(1,...rows.map(r=>r.v||0));return rows.length?rows.map(r=>`<div class="r"><span style="flex:1">${esc(r.a)}${r.sub?`<br><small>${esc(r.sub)}</small>`:''}${bars?`<div class="bar" style="width:${Math.max(0,r.v/max*100)}%"></div>`:''}</span><span class="${r.c}">${esc(r.b)}</span></div>`).join(''):'<p><small>Nothing to show for this period.</small></p>'};
const rank=(pairs,n=5)=>{const m={};pairs.forEach(([k,v])=>m[k]=(m[k]||0)+v);return Object.entries(m).sort((a,b)=>b[1]-a[1]).slice(0,n).map(([k,v])=>({...row(k,inr(v)),v}))};
const age=d=>d?Math.floor((new Date($('to').value)-new Date(`${d.slice(0,4)}-${d.slice(4,6)}-${d.slice(6)}`))/864e5):0;
// Tally signs: debit is negative, credit is positive
function pl(){
 const prim=D.groups.filter(x=>x.rev&&!D.groups.some(y=>y.n==x.p));
 const stockChange=sum(D.stock,s=>s.v-s.ov);
 return{prim,stockChange,net:sum(prim,x=>x.b)+stockChange};
}
const owed=recv=>{const names=new Set(inGroup(recv?'Sundry Debtors':'Sundry Creditors').map(l=>l.n));return D.bills.filter(b=>names.has(b.p)&&(recv?b.b<0:b.b>0))};
const vrows=a=>a.map(v=>row(v.party||v.t,inr(v.amt),`${day(v.d)}, ${v.t} ${v.no}`));
const lrows=a=>a.filter(l=>l.b).map(l=>row(l.n,drcr(l.b),l.p));
const R={
 'Day book':()=>vrows(D.vouchers),
 ...Object.fromEntries([['Sales register','Sales'],['Purchase register','Purchase'],['Receipts','Receipt'],['Payments','Payment'],['Contra','Contra'],['Journal','Journal'],['Credit notes','Credit Note'],['Debit notes','Debit Note']].map(([k,t])=>[k,()=>vrows(vt(t))])),
 'Trial balance':()=>[...lrows(D.ledgers),row('Total debit',inr(sum(D.ledgers,l=>Math.max(-l.b,0)))),row('Total credit',inr(sum(D.ledgers,l=>Math.max(l.b,0))))],
 'Profit and loss':()=>{const p=pl();return[...p.prim.filter(x=>x.b).map(x=>row(x.n,drcr(x.b),'',x.b<0?'out':'in')),row('Change in stock',inr(p.stockChange)),row(p.net<0?'Net loss':'Net profit',inr(p.net),'',p.net<0?'out':'in')]},
 'Balance sheet':()=>[...D.groups.filter(x=>!x.rev&&x.b&&!D.groups.some(y=>y.n==x.p)).map(x=>row(x.n,drcr(x.b),x.b<0?'Asset':'Liability')),...lrows(D.ledgers.filter(l=>l.n=='Profit & Loss A/c')),row('Current period result',inr(pl().net),pl().net<0?'Loss':'Profit')],
 'Cash and bank':()=>lrows(inGroup('Cash-in-Hand','Bank Accounts','Bank OD A/c')),
 'Ledger balances':()=>lrows(D.ledgers),
 'Receivables':()=>owed(true).map(b=>row(b.p,inr(b.b),`${b.n}, billed ${day(b.d)}, ${age(b.d)} days old`)),
 'Payables':()=>owed(false).map(b=>row(b.p,inr(b.b),`${b.n}, billed ${day(b.d)}, ${age(b.d)} days old`)),
 'Stock summary':()=>D.stock.map(s=>row(s.n,inr(s.v),s.qty))
};
function home(){
 const net=(t,r)=>sum(vt(t),v=>v.amt)-sum(vt(r),v=>v.amt),sales=net('Sales','Credit Note'),buy=net('Purchase','Debit Note');
 const cash=-sum(inGroup('Cash-in-Hand','Bank Accounts','Bank OD A/c'),l=>l.b),rec=owed(true),pay=owed(false),r=sum(rec,b=>-b.b),p=sum(pay,b=>b.b),profit=pl().net;
 const old=sum(rec.filter(b=>age(b.d)>90),b=>-b.b),idle=D.stock.filter(s=>s.v>0&&!vt('Sales').some(v=>v.items.some(i=>i.n==s.n)));
 const tips=[];
 if(old)tips.push(`${inr(old)} of receivables (${Math.round(old/r*100)}%) is over 90 days from bill date. Follow up on these first.`);
 if(p>cash+r)tips.push('Payables exceed cash plus receivables. Plan supplier payments.');else if(p>cash)tips.push('Cash and bank do not cover payables. You depend on collections.');
 if(profit<0)tips.push('The books show a loss. Open Profit and loss to see the largest expenses.');
 const best=rank(vt('Sales').map(v=>[v.party,v.amt]),1)[0],total=sum(vt('Sales'),v=>v.amt);
 if(best&&best.v/total>.3)tips.push(`${best.a} is ${Math.round(best.v/total*100)}% of sales, a concentration risk.`);
 if(idle.length)tips.push(`${idle.length} stock items worth ${inr(sum(idle,s=>s.v))} have no item sales in this period.`);
 const k=[['Net sales',inr(sales)],['Net purchases',inr(buy)],[profit<0?'Net loss':'Net profit',inr(profit)],['Cash and bank',(cash<0?'−':'')+inr(cash)],['To receive',inr(r)],['To pay',inr(p)]];
 const months=rank(vt('Sales').map(v=>[v.d.slice(4,6)+'/'+v.d.slice(0,4),v.amt]),99).sort((a,b)=>(a.a.slice(3)+a.a).localeCompare(b.a.slice(3)+b.a));
 const sec=(t,rows)=>`<h2>${t}</h2>${list(rows,true)}`;
 return `<div class="k">${k.map(([a,b])=>`<div><small>${a}</small><b>${b}</b></div>`).join('')}</div><h2>Needs attention</h2><div class="box">${tips.map(t=>`<p>${esc(t)}</p>`).join('')||'No warnings from these checks.'}</div>`
 +sec('Sales by month',months)+sec('Top customers',rank(vt('Sales').map(v=>[v.party,v.amt])))+sec('Top items sold',rank(vt('Sales').flatMap(v=>v.items.map(i=>[i.n,i.v]))))+sec('Receivables by age',rank(rec.map(b=>{const a=age(b.d);return[a>90?'Over 90 days':a>60?'61 to 90 days':a>30?'31 to 60 days':'0 to 30 days',-b.b]})));
}

const chartColors=['#16845d','#4778c7','#e39a36','#b65b79','#8064b5','#299ca4'];
const shortMoney=n=>n>=1e7?'₹'+(n/1e7).toFixed(1)+'Cr':n>=1e5?'₹'+(n/1e5).toFixed(1)+'L':n>=1e3?'₹'+(n/1e3).toFixed(1)+'k':'₹'+Math.round(n);
const safeMax=a=>Math.max(1,...a.map(x=>Math.abs(x)));
function barSvg(items,{height=150}={}){
 if(!items.length)return '<div class="vempty">No data for this period</div>';
 const max=safeMax(items.map(x=>x.v)),left=items.some(x=>x.label.length>12)?94:76,w=320,rowH=height/items.length;
 return `<svg viewBox="0 0 ${w} ${height}" role="img" aria-label="Horizontal bar chart">${items.map((x,i)=>{
  const y=i*rowH+rowH*.2,bw=Math.max(1,(w-left-48)*Math.max(0,x.v)/max);
  return `<text x="0" y="${y+rowH*.48}" font-size="10" fill="var(--mut)">${esc(x.label.length>15?x.label.slice(0,14)+'…':x.label)}</text><rect x="${left}" y="${y}" width="${w-left-48}" height="${Math.max(7,rowH*.52)}" rx="4" fill="var(--line)"/><rect x="${left}" y="${y}" width="${bw}" height="${Math.max(7,rowH*.52)}" rx="4" fill="${chartColors[i%chartColors.length]}"/><text x="${w-2}" y="${y+rowH*.48}" text-anchor="end" font-size="9" fill="var(--ink)">${shortMoney(x.v)}</text>`;
 }).join('')}</svg>`;
}
function lineSvg(series){
 const vals=series.flatMap(s=>s.values.map(x=>x.v)),max=safeMax(vals),w=330,h=155,p=25;
 if(!series.some(s=>s.values.length))return '<div class="vempty">No voucher data for this period</div>';
 const labels=series[0].values.map(x=>x.label),n=Math.max(1,labels.length-1),x=i=>p+i*(w-2*p)/n,y=v=>h-p-(v/max)*(h-2*p);
 return `<svg viewBox="0 0 ${w} ${h}" role="img" aria-label="Monthly sales and purchases line chart">${[0,.5,1].map(k=>`<line x1="${p}" x2="${w-p}" y1="${y(max*k)}" y2="${y(max*k)}" stroke="var(--line)"/><text x="2" y="${y(max*k)+3}" font-size="9" fill="var(--mut)">${shortMoney(max*k)}</text>`).join('')}${series.map((s,j)=>`<polyline fill="none" stroke="${chartColors[j]}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" points="${s.values.map((v,i)=>`${x(i)},${y(v.v)}`).join(' ')}"/>${s.values.map((v,i)=>`<circle cx="${x(i)}" cy="${y(v.v)}" r="3" fill="${chartColors[j]}"/>`).join('')}`).join('')}${labels.map((l,i)=>`<text x="${x(i)}" y="${h-5}" text-anchor="middle" font-size="9" fill="var(--mut)">${esc(l)}</text>`).join('')}</svg>`;
}
function donutSvg(items){
 const total=sum(items,x=>x.v);
 if(!total)return '<div class="vempty">No voucher data for this period</div>';
 let offset=0;const r=43,c=2*Math.PI*r;
 const arcs=items.map((x,i)=>{const len=x.v/total*c,a=`<circle cx="65" cy="65" r="${r}" fill="none" stroke="${chartColors[i%chartColors.length]}" stroke-width="17" stroke-dasharray="${len} ${c-len}" stroke-dashoffset="${-offset}" transform="rotate(-90 65 65)"/>`;offset+=len;return a}).join('');
 return `<svg viewBox="0 0 130 130" role="img" aria-label="Voucher mix doughnut chart">${arcs}<text x="65" y="62" text-anchor="middle" font-size="11" fill="var(--mut)">Total</text><text x="65" y="77" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ink)">${shortMoney(total)}</text></svg>`;
}
function legend(items){return `<div class="vlegend">${items.map((x,i)=>`<span><i class="dot" style="background:${chartColors[i%chartColors.length]}"></i>${esc(x.label)}</span>`).join('')}</div>`}
function visuals(){
 const monthMap=(type)=>{const m={};vt(type).forEach(v=>{const k=v.d.slice(0,4)+'-'+v.d.slice(4,6);m[k]=(m[k]||0)+v.amt});return m};
 const sm=monthMap('Sales'),pm=monthMap('Purchase'),keys=[...new Set([...Object.keys(sm),...Object.keys(pm)])].sort();
 const months=keys.map(k=>({label:k.slice(5)+'/'+k.slice(2,4),s:sm[k]||0,p:pm[k]||0}));
 const sales= sum(vt('Sales'),v=>v.amt),purchases=sum(vt('Purchase'),v=>v.amt);
 const types=['Sales','Purchase','Receipt','Payment','Contra','Journal','Credit Note','Debit Note'].map(t=>({label:t,v:sum(vt(t),v=>v.amt)})).filter(x=>x.v>0);
 const customers=rank(vt('Sales').map(v=>[v.party||'Unknown',v.amt]),6).map(x=>({label:x.a,v:x.v}));
 const items=rank(vt('Sales').flatMap(v=>v.items.map(i=>[i.n,i.v])),6).map(x=>({label:x.a,v:x.v}));
 const rec=owed(true),pay=owed(false);
 const ages=[['0–30 days',0],['31–60 days',0],['61–90 days',0],['Over 90 days',0]];
 rec.forEach(b=>{const a=age(b.d);ages[a>90?3:a>60?2:a>30?1:0][1]+=-b.b});
 const stock=D.stock.filter(s=>s.v>0).sort((a,b)=>b.v-a.v).slice(0,6).map(s=>({label:s.n,v:s.v}));
 const cash=-sum(inGroup('Cash-in-Hand'),l=>l.b),bank=-sum(inGroup('Bank Accounts','Bank OD A/c'),l=>l.b);
 const cards=[
  `<div class="vcard wide"><h2>Sales vs purchases by month</h2>${lineSvg([{name:'Sales',values:months.map(x=>({label:x.label,v:x.s}))},{name:'Purchases',values:months.map(x=>({label:x.label,v:x.p}))}])}${legend([{label:'Sales'},{label:'Purchases'}])}</div>`,
  `<div class="vcard"><h2>Voucher mix</h2>${donutSvg(types)}${legend(types)}</div>`,
  `<div class="vcard"><h2>Receivables ageing</h2>${barSvg(ages.map(([label,v])=>({label,v})),{height:132})}</div>`,
  `<div class="vcard wide"><h2>Top customers by sales</h2>${barSvg(customers,{height:Math.max(110,customers.length*29)})}</div>`,
  `<div class="vcard wide"><h2>Top items sold</h2>${barSvg(items,{height:Math.max(110,items.length*29)})}</div>`,
  `<div class="vcard wide"><h2>Stock value (top items)</h2>${barSvg(stock,{height:Math.max(110,stock.length*29)})}</div>`,
  `<div class="vcard"><h2>Cash in hand</h2><div class="vmetric">${shortMoney(Math.abs(cash))}</div><div class="vsub">${cash<0?'Credit balance':'Debit balance'}</div></div>`,
  `<div class="vcard"><h2>Bank & OD</h2><div class="vmetric">${shortMoney(Math.abs(bank))}</div><div class="vsub">${bank<0?'Credit balance':'Debit balance'}</div></div>`,
  `<div class="vcard"><h2>Receivables</h2><div class="vmetric">${shortMoney(sum(rec,b=>-b.b))}</div><div class="vsub">${rec.length} outstanding bills</div></div>`,
  `<div class="vcard"><h2>Payables</h2><div class="vmetric">${shortMoney(sum(pay,b=>b.b))}</div><div class="vsub">${pay.length} outstanding bills</div></div>`
 ];
 return `<h2>Visual analytics</h2><p><small>Charts use the currently selected company and date range.</small></p><div class="vgrid">${cards.join('')}</div>`;
}

// ---------- Hidden Insights ----------
const pct=(a,b)=>b?Math.round(a/b*100):0;
const signed=n=>(n<0?'−':'')+shortMoney(Math.abs(n));
const mkey=d=>d.slice(0,6),mname=k=>new Date(+k.slice(0,4),+k.slice(4)-1,1).toLocaleString('en-IN',{month:'short',year:'2-digit'});
const shift=(k,n)=>{const d=new Date(+k.slice(0,4),+k.slice(4)-1+n,1);return d.getFullYear()+String(d.getMonth()+1).padStart(2,'0')};
const addTo=(m,k,v)=>m[k]=(m[k]||0)+v;
function forecast(){
 const m={};D.history.forEach(v=>{if(v.base=='Sales')addTo(m,mkey(v.d),v.amt);if(v.base=='Credit Note')addTo(m,mkey(v.d),-v.amt)});
 const end=$('to').value.replace(/-/g,''),endDay=new Date($('to').value),next=new Date(endDay);next.setDate(next.getDate()+1);
 const lastFull=next.getDate()==1?mkey(end):shift(mkey(end),-1),first=Object.keys(m).sort()[0];
 const keys=[];if(first)for(let k=first;k<=lastFull;k=shift(k,1))keys.push(k);
 const use=keys.slice(-12),y=use.map(k=>m[k]||0),n=y.length;
 if(n<4)return{use,y,ahead:[]};
 const mx=(n-1)/2,my=sum(y,v=>v)/n,slope=sum(y.map((v,i)=>(i-mx)*(v-my)),v=>v)/sum(y.map((_,i)=>(i-mx)**2),v=>v);
 const err=Math.sqrt(sum(y.map((v,i)=>(v-my-slope*(i-mx))**2),v=>v)/(n-2));
 const ahead=[1,2,3].map(h=>{const f=Math.max(0,my+slope*(n-1+h-mx));return{k:shift(lastFull,h),v:f,lo:Math.max(0,f-err),hi:f+err}});
 return{use,y,ahead,slope};
}
function analyse(){
 const net=(a,b)=>sum(vt(a),v=>v.amt)-sum(vt(b),v=>v.amt),sales=net('Sales','Credit Note'),buy=net('Purchase','Debit Note'),profit=pl().net;
 const cash=-sum(inGroup('Cash-in-Hand','Bank Accounts','Bank OD A/c'),l=>l.b),rec=owed(true),pay=owed(false),r=sum(rec,b=>-b.b),p=sum(pay,b=>b.b);
 const days=Math.max(1,Math.round((new Date($('to').value)-new Date($('from').value))/864e5)+1);
 const dso=sales>0?Math.round(r/sales*days):null,dpo=buy>0?Math.round(p/buy*days):null;
 const risks=[],opps=[],add=(list,level,title,amount,detail,action)=>list.push({level,title,amount,detail,action});
 // risks
 const old=rec.filter(b=>age(b.d)>90),oldV=sum(old,b=>-b.b);
 if(oldV){const who=rank(old.map(b=>[b.p,-b.b]),3).map(x=>x.a).join(', ');add(risks,pct(oldV,r)>25?'High':'Medium','Receivables over 90 days',oldV,`${old.length} bills, ${pct(oldV,r)}% of money owed to you.`,`Call ${who} this week and agree payment dates.`)}
 if(p>cash+r)add(risks,'High','Payables exceed cash and receivables',p-cash-r,'Collecting every open bill would still not cover suppliers.','Agree instalments with the largest suppliers and hold non-essential purchases.');
 else if(p>cash)add(risks,'Medium','Cash does not cover payables',p-cash,'You depend on customer collections to pay suppliers.','Schedule supplier payments after expected receipts.');
 const conc=(type,label,action)=>{const total=sum(vt(type),v=>v.amt),top=rank(vt(type).map(v=>[v.party,v.amt]),1)[0];if(top&&top.v/total>.3)add(risks,top.v/total>.5?'High':'Medium',`${label} concentration`,top.v,`${top.a} is ${pct(top.v,total)}% of ${type.toLowerCase()}.`,action)};
 conc('Sales','Customer','Win more business from other customers and set a credit limit for this one.');
 conc('Purchase','Supplier','Get a quote from a second supplier.');
 inGroup('Cash-in-Hand').filter(l=>l.b>0).forEach(l=>add(risks,'High',`Negative cash: ${l.n}`,l.b,'A cash ledger cannot hold less than zero.','Look for a missing receipt or a wrongly dated payment.'));
 const neg=D.stock.filter(s=>num(s.qty)<0);
 if(neg.length)add(risks,'Medium','Negative stock',sum(neg,s=>Math.abs(s.v)),`${neg.length} items show negative quantity, e.g. ${neg[0].n}.`,'Enter the missing purchases or correct the sales quantities.');
 const seen={};D.vouchers.filter(v=>['Sales','Purchase','Payment','Receipt'].includes(v.base)&&v.amt).forEach(v=>(seen[[v.base,v.d,v.party,v.amt].join('|')]??=[]).push(v));
 const dup=Object.values(seen).filter(a=>a.length>1);
 if(dup.length)add(risks,'Medium','Possible duplicate entries',sum(dup,a=>a[0].amt*(a.length-1)),`${dup.length} sets share type, date, party and amount. First: ${dup[0][0].party}, ${day(dup[0][0].d)}.`,'Compare them with the source bills. Some may be genuine repeats.');
 if(profit<0)add(risks,'High','Loss for the period',-profit,'Expenses exceed income in the books.','Review the largest expense ledgers below.');
 const fc=forecast();
 if(fc.y.length>=4){const last=fc.y.at(-1),avg=sum(fc.y.slice(-4,-1),v=>v)/3;if(avg>0&&last<avg*.8)add(risks,'Medium','Sales slowdown',avg-last,`${mname(fc.use.at(-1))} was ${pct(avg-last,avg)}% below the previous three-month average.`,'Check which regular customers ordered less.')}
 // item margins from average buy and sell rates
 const it={};D.history.forEach(v=>{const side=v.base=='Sales'?'s':v.base=='Purchase'?'p':null;if(side)v.items.forEach(i=>{if(!i.q)return;const x=it[i.n]??={n:i.n,sv:0,sq:0,pv:0,pq:0};x[side+'v']+=i.v;x[side+'q']+=i.q})});
 const margins=Object.values(it).filter(x=>x.sq&&x.pq).map(x=>{const sell=x.sv/x.sq,cost=x.pv/x.pq;return{n:x.n,sell,cost,m:(sell-cost)/sell,sv:x.sv}}).sort((a,b)=>a.m-b.m);
 const loss=margins.filter(x=>x.m<0);
 if(loss.length)add(opps,'High','Items sold below cost',sum(loss,x=>x.sv*-x.m),`${loss.length} items, led by ${loss[0].n}.`,'Raise the selling price or renegotiate the purchase rate.');
 if(margins.length>2){const mid=margins[Math.floor(margins.length/2)].m,low=margins.filter(x=>x.m>=0&&x.m<mid-.05);if(low.length)add(opps,'Medium','Low-margin items',sum(low,x=>x.sv*(mid-x.m)),`Extra margin if ${low.length} items reached your median margin of ${Math.round(mid*100)}%, at the same volume.`,`Review pricing, starting with ${low[0].n}.`)}
 // lapsed customers
 const cust={};D.history.filter(v=>v.base=='Sales'&&v.party).forEach(v=>{const c=cust[v.party]??={n:v.party,total:0,count:0,last:''};c.total+=v.amt;c.count++;if(v.d>c.last)c.last=v.d});
 const lapsed=Object.values(cust).filter(c=>c.count>1&&age(c.last)>60).sort((a,b)=>b.total-a.total);
 if(lapsed.length)add(opps,'Medium','Repeat customers gone quiet',sum(lapsed,c=>c.total),`${lapsed.length} bought more than once but not in 60 days. Amount shown is their past sales.`,`Contact ${lapsed.slice(0,3).map(c=>c.n).join(', ')}.`);
 const idle=D.stock.filter(s=>s.v>0&&!vt('Sales').some(v=>v.items.some(i=>i.n==s.n))).sort((a,b)=>b.v-a.v);
 if(idle.length&&vt('Sales').some(v=>v.items.length))add(opps,'Medium','Cash locked in unsold stock',sum(idle,s=>s.v),`${idle.length} items had no sales in this period.`,`Discount or return slow items, starting with ${idle[0].n}.`);
 const expense=D.ledgers.filter(l=>l.b<0&&D.groups.some(x=>x.n==l.p&&x.rev)&&!under(l.p,'Purchase Accounts')).sort((a,b)=>a.b-b.b).slice(0,6);
 if(expense.length)add(opps,'Low','Expense review',-sum(expense.slice(0,3),l=>l.b)*.05,`Scenario: a 5% saving on your three largest expenses.`,`Review ${expense.slice(0,3).map(l=>l.n).join(', ')}.`);
 const order={High:0,Medium:1,Low:2};risks.sort((a,b)=>order[a.level]-order[b.level]||b.amount-a.amount);opps.sort((a,b)=>b.amount-a.amount);
 return{sales,profit,cash,r,p,dso,dpo,risks,opps,fc,margins,expense,lapsed};
}

function fcSvg(fc){
 const pts=fc.use.map((k,i)=>({k,v:fc.y[i]})),all=[...pts,...fc.ahead];
 if(all.length<2)return '<div class="vempty">Not enough monthly history yet.</div>';
 const max=safeMax(all.map(a=>a.hi??a.v)),w=640,h=210,x=i=>50+i*(w-70)/(all.length-1),y=v=>h-28-Math.max(0,v)/max*(h-42),n=pts.length;
 const line=a=>a.map(([i,v])=>x(i)+','+y(v)).join(' ');
 const fwd=fc.ahead.map((a,j)=>[n+j,a.v]),join=[[n-1,pts[n-1]?.v||0]];
 return `<svg viewBox="0 0 ${w} ${h}" role="img" aria-label="Monthly net sales and three month forecast">${[0,.5,1].map(t=>`<line x1="50" x2="${w-20}" y1="${y(max*t)}" y2="${y(max*t)}" stroke="var(--line)"/><text x="0" y="${y(max*t)+3}" font-size="10" fill="var(--mut)">${shortMoney(max*t)}</text>`).join('')}`
 +(fc.ahead.length?`<polygon fill="#e8a80033" points="${line([...join,...fc.ahead.map((a,j)=>[n+j,a.hi]),...fc.ahead.map((a,j)=>[n+j,a.lo]).reverse()])}"/><polyline fill="none" stroke="#e8a800" stroke-width="3" stroke-dasharray="6 4" points="${line([...join,...fwd])}"/>`:'')
 +`<polyline fill="none" stroke="#2b6cb0" stroke-width="3" points="${line(pts.map((a,i)=>[i,a.v]))}"/>${all.map((a,i)=>i%Math.ceil(all.length/8)?'':`<text x="${x(i)}" y="${h-8}" text-anchor="middle" font-size="10" fill="var(--mut)">${mname(a.k)}</text>`).join('')}</svg>`;
}
function insights(){
 const a=analyse(),s=D.status;
 const tile=(label,value,note,tone='')=>`<div class="pt ${tone}"><small>${label}</small><b>${value}</b><small>${note}</small></div>`;
 const panel=(title,body,cls='')=>`<section class="pp ${cls}"><h2>${title}</h2>${body}</section>`;
 const cards=(list,empty)=>list.map(x=>`<div class="al ${x.level}"><div><b>${esc(x.title)}</b><strong>${inr(x.amount)}</strong></div><p>${esc(x.detail)}</p><small>${x.level} priority</small></div>`).join('')||`<p><small>${empty}</small></p>`;
 const tbl=(head,rows)=>rows.length?`<div class="scroll"><table><tr>${head.map(h=>`<th>${h}</th>`).join('')}</tr>${rows.map(r=>`<tr>${r.map(c=>`<td>${c}</td>`).join('')}</tr>`).join('')}</table></div>`:'<p><small>Not enough data in your records.</small></p>';
 const todo=[...a.risks,...a.opps].sort((x,y)=>({High:0,Medium:1,Low:2}[x.level]-{High:0,Medium:1,Low:2}[y.level])||y.amount-x.amount).slice(0,6);
 const f=a.fc;
 return `<div class="pbi">
 ${tile('Net sales',signed(a.sales),'Selected period')}
 ${tile(a.profit<0?'Net loss':'Net profit',signed(a.profit),a.sales>0?pct(a.profit,a.sales)+'% of net sales':'',a.profit<0?'bad':'good')}
 ${tile('Cash and bank',signed(a.cash),'As at end date',a.cash<a.p?'bad':'good')}
 ${tile('To receive',signed(a.r),a.dso==null?'No sales':'About '+a.dso+' days of sales')}
 ${tile('To pay',signed(a.p),a.dpo==null?'No purchases':'About '+a.dpo+' days of purchases')}
 ${tile('Open risks',a.risks.length,a.risks.filter(x=>x.level=='High').length+' high priority',a.risks.some(x=>x.level=='High')?'bad':'')}
 ${panel('Net sales and forecast',fcSvg(f)+(f.ahead.length?tbl(['Month','Forecast','Likely range'],f.ahead.map(x=>[mname(x.k),inr(x.v),inr(x.lo)+' to '+inr(x.hi)]))+`<p><small>Straight-line trend of ${f.use.length} complete months. It does not allow for seasons or one-off orders.</small></p>`:'<p><small>A forecast needs at least 4 complete months of sales.</small></p>'),'two')}
 ${panel('What to do next',todo.length?`<ol>${todo.map(x=>`<li>${esc(x.action)}<br><small>${esc(x.title)}, ${inr(x.amount)}</small></li>`).join('')}</ol>`:'<p><small>No actions from these checks.</small></p>')}
 ${panel('Risk alerts',cards(a.risks,'No risks found by these checks.'))}
 ${panel('Profit opportunities',cards(a.opps,'No opportunities found by these checks.'))}
 ${panel('Lowest item margins',tbl(['Item','Avg cost','Avg price','Margin'],a.margins.slice(0,8).map(x=>[esc(x.n),inr(x.cost),inr(x.sell),`<span class="${x.m<0?'out':'in'}">${Math.round(x.m*100)}%</span>`])))}
 ${panel('Largest expenses',tbl(['Ledger','Amount'],a.expense.map(l=>[esc(l.n),inr(l.b)])))}
 ${panel('Customers to win back',tbl(['Customer','Last sale','Past sales'],a.lapsed.slice(0,8).map(c=>[esc(c.n),day(c.last),inr(c.total)])))}
 ${panel('Data transfer',`<p>${s.total} vouchers stored. Latest sequence number ${s.lastSeq}.</p>`+tbl(['Time','New','Edited','Deleted','Total'],s.log.map(l=>[esc(l.at.slice(5,16)),l.added,l.changed,l.deleted,l.total])),'three')}
 </div>`;
}

function table(){const rows=R[report]().filter(r=>(r.a+r.sub).toLowerCase().includes(q.toLowerCase()));$('rows').innerHTML=`<p><small>${rows.length} rows${rows.length>300?', showing 300. Search or download for the rest':''}</small></p>`+list(rows.slice(0,300))}
function draw(){
 $('nav').innerHTML=['Home','Reports','Visuals','Hidden Insights'].map(t=>`<button class="${t==tab?'on':''}" data-tab="${t}">${t}</button>`).join('');
 document.body.classList.toggle('wide',tab=='Hidden Insights');
 if(!D)return;
 if(tab=='Home')$('m').innerHTML=home();
 else if(tab=='Visuals')$('m').innerHTML=visuals();
 else if(tab=='Hidden Insights')$('m').innerHTML=insights();
 else if(!report)$('m').innerHTML='<div class="menu">'+Object.keys(R).map(k=>`<button data-r="${k}">${k}</button>`).join('')+'</div>';
 else{$('m').innerHTML=`<h2>${report}</h2><div class="f"><input id="q" placeholder="Search" value="${esc(q)}"><button id="csv">Download CSV</button></div><div id="rows"></div>`;table();
  $('q').oninput=e=>{q=e.target.value;table()};
  $('csv').onclick=()=>{const c=s=>`"${String(s??'').replace(/^[=+@-]/,"'$&").replace(/"/g,'""')}"`,a=document.createElement('a');a.href=URL.createObjectURL(new Blob(['\ufeffName,Details,Amount\n'+R[report]().map(r=>[r.a,r.sub,r.b].map(c).join()).join('\n')]));a.download=report+'.csv';a.click()};}
}
document.onclick=e=>{const t=e.target.dataset;if(t.tab){tab=t.tab;report=null;q='';draw()}if(t.r){report=t.r;draw()}};
$('go').onclick=()=>load();$('co').onchange=()=>load();
$('now').onclick=async()=>{$('st').textContent='Syncing…';await fetch('/api/sync',{method:'POST',headers:{'X-Tally-App':'1'}});await load(true)};
async function loadUrl(){try{$('url').value=(await (await fetch('/api/settings')).json()).tally}catch(e){}}
$('save').onclick=async()=>{
 $('st').textContent='Checking Tally…';
 try{
  const r=await fetch('/api/settings',{method:'POST',headers:{'X-Tally-App':'1','Content-Type':'application/json'},body:JSON.stringify({url:$('url').value})});
  if(!r.ok){$('st').textContent=await r.text();return}
  await loadUrl();await load();
 }catch(e){$('st').textContent='Server not reachable'}
};
loadUrl();draw();load().then(poll);
</script></html>
"""

#!/usr/bin/env python3
"""Tally mobile dashboard (Flask). Tally -> SQLite (incremental) -> website.
Install: pip install flask

Run the website:   python tally_app_flask.py
  phone on same Wi-Fi:  add --pin 4821
  Tally on another PC:  type its address in the box at the top of the website and press Save
                        (or start with --tally http://192.168.1.20:9000)
  different web port:   add --port 8080

Test the Tally connection only (no website):
  python tally_app_flask.py --test                      # list companies open in Tally
  python tally_app_flask.py --test "Your Company Name"  # also fetch ledgers, stock, vouchers etc.
"""
import base64, datetime as dt, hmac, json, os, re, sqlite3, sys, threading, time, urllib.request
import xml.etree.ElementTree as ET
from contextlib import closing
from xml.sax.saxutils import escape
from flask import Flask, Response, jsonify, request

def opt(flag, default):
    return sys.argv[sys.argv.index(flag) + 1] if flag in sys.argv and sys.argv.index(flag) + 1 < len(sys.argv) else default

TALLY = opt("--tally", "http://localhost:9000")   # <-- Tally's server address
PORT = int(opt("--port", 8080))                   # <-- port of this website
DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tally_data.db")
EVERY = 10         # seconds between checks for new records
RECONCILE = 60     # seconds between checks for deleted vouchers
FULL_MASTERS = 300 # seconds between forced re-reads of balances
PIN = sys.argv[sys.argv.index("--pin") + 1] if "--pin" in sys.argv else None

LOCK = threading.Lock()  # Tally handles requests serially
ACTIVE = {}              # company and period the website is looking at
STATE = {"error": "", "checked": ""}
LAST = {}                # (what, company, ...) -> time or marker

# ---------- database ----------
def db():
    c = sqlite3.connect(DB, timeout=30)
    c.row_factory = sqlite3.Row
    return c

def init_db():
    with closing(db()) as c, c:
        c.execute("PRAGMA journal_mode=WAL")
        c.executescript("""
        CREATE TABLE IF NOT EXISTS vouchers(
          seq INTEGER PRIMARY KEY AUTOINCREMENT,  -- order of arrival: 1, 2, 3 ...
          company TEXT, guid TEXT, masterid INTEGER, alterid INTEGER,
          date TEXT, type TEXT, number TEXT, party TEXT, amount REAL,
          entries TEXT, items TEXT, cancelled INTEGER, deleted INTEGER DEFAULT 0, synced_at TEXT,
          UNIQUE(company, guid));
        CREATE TABLE IF NOT EXISTS masters(
          company TEXT, period TEXT, kind TEXT, key TEXT, data TEXT,
          PRIMARY KEY(company, period, kind, key));
        CREATE TABLE IF NOT EXISTS sync_state(company TEXT PRIMARY KEY, last_alterid INTEGER);
        CREATE TABLE IF NOT EXISTS sync_log(
          id INTEGER PRIMARY KEY AUTOINCREMENT, at TEXT, company TEXT,
          added INTEGER, changed INTEGER, deleted INTEGER, total INTEGER);
        CREATE TABLE IF NOT EXISTS meta(key TEXT PRIMARY KEY, value TEXT);
        """)

# ---------- Tally ----------
def ask(kind, fields, co="", frm="", to="", where=""):
    """Read-only export of one collection."""
    static = "<SVEXPORTFORMAT>$$SysName:XML</SVEXPORTFORMAT>"
    if frm: static += f'<SVFROMDATE TYPE="Date">{frm}</SVFROMDATE><SVTODATE TYPE="Date">{to}</SVTODATE>'
    if co: static += f"<SVCURRENTCOMPANY>{escape(co)}</SVCURRENTCOMPANY>"
    flt = "<FILTER>AppFilter</FILTER>" if where else ""
    formula = f'<SYSTEM TYPE="Formulae" NAME="AppFilter">{escape(where)}</SYSTEM>' if where else ""
    body = ("<ENVELOPE><HEADER><VERSION>1</VERSION><TALLYREQUEST>Export</TALLYREQUEST><TYPE>Collection</TYPE><ID>App</ID></HEADER>"
            f"<BODY><DESC><STATICVARIABLES>{static}</STATICVARIABLES><TDL><TDLMESSAGE>"
            f'<COLLECTION NAME="App" ISMODIFY="No"><TYPE>{kind}</TYPE><FETCH>{fields}</FETCH>{flt}</COLLECTION>{formula}'
            "</TDLMESSAGE></TDL></DESC></BODY></ENVELOPE>").encode()
    try:
        raw = urllib.request.urlopen(urllib.request.Request(TALLY, body, {"Content-Type": "text/xml;charset=utf-8"}), timeout=600).read()
    except OSError as e:
        raise RuntimeError(f"Cannot reach Tally at {TALLY}: {e}")
    enc = "utf-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-16-le" if raw[1:2] == b"\0" else "utf-8"
    t = raw.decode(enc, "replace")
    t = re.sub(r"&#([0-8]|1[124-9]|2\d|3[01]);|[\x00-\x08\x0b\x0c\x0e-\x1f]", "", t)
    t = re.sub(r"<(/?)\w+:", r"<\1", t)
    root = ET.fromstring(t)
    err = root.find(".//LINEERROR")
    if err is not None: raise RuntimeError(err.text)
    col = root.find(".//COLLECTION")
    if col is None: raise RuntimeError("Unexpected reply from Tally")
    return list(col)

def g(e, tag): return (e.findtext(tag) or "").strip()
def nm(e): return e.get("NAME") or g(e, "NAME") or (e.findtext(".//NAME") or "").strip()
def num(s):
    m = re.search(r"-?\d+(\.\d+)?", str(s).replace(",", ""))
    return float(m.group()) if m else 0.0

def parse_voucher(e):
    lines = e.findall("ALLLEDGERENTRIES.LIST") or e.findall("LEDGERENTRIES.LIST")
    entries = [[g(x, "LEDGERNAME"), num(g(x, "AMOUNT"))] for x in lines]
    amount = max(sum(max(a, 0) for _, a in entries), sum(max(-a, 0) for _, a in entries))
    items = [{"n": g(x, "STOCKITEMNAME"), "v": abs(num(g(x, "AMOUNT"))),
              "q": abs(num(g(x, "BILLEDQTY") or g(x, "ACTUALQTY")))}
             for x in e.findall("ALLINVENTORYENTRIES.LIST") if g(x, "STOCKITEMNAME")]
    return dict(
        guid=g(e, "GUID") or e.get("REMOTEID") or "M" + g(e, "MASTERID"),
        masterid=int(num(g(e, "MASTERID"))), alterid=int(num(g(e, "ALTERID"))),
        date=g(e, "DATE"), type=g(e, "VOUCHERTYPENAME"), number=g(e, "VOUCHERNUMBER"),
        party=g(e, "PARTYLEDGERNAME") or (entries[0][0] if entries else ""), amount=amount,
        entries=json.dumps(entries), items=json.dumps(items),
        cancelled=int(g(e, "ISCANCELLED") == "Yes" or g(e, "ISOPTIONAL") == "Yes"))

# ---------- sync ----------
VFIELDS = ("Date,VoucherTypeName,VoucherNumber,PartyLedgerName,IsCancelled,IsOptional,GUID,MasterID,AlterID,"
           "AllLedgerEntries.*,LedgerEntries.*,AllInventoryEntries.*")

def company_list():
    return {nm(e): e for e in ask("Company", "Name,BooksFrom,AltVchId,AltMstId")}

def sync_vouchers(co, info, reconcile):
    frm = g(info, "BOOKSFROM") or "20000401"
    to = f"{dt.date.today().year + 1}1231"
    with closing(db()) as c:
        row = c.execute("SELECT last_alterid FROM sync_state WHERE company=?", (co,)).fetchone()
    last = row[0] if row else 0
    top = int(num(g(info, "ALTVCHID")))
    if top and top < last: last, reconcile = 0, True  # company restored from an older backup
    # only records created or edited after the last one we saved
    new = sorted(map(parse_voucher, ask("Voucher", VFIELDS, co, frm, to, f"$AlterID > {last}")),
                 key=lambda v: v["alterid"])
    alive = None
    if reconcile:  # light request (IDs only) to spot deleted vouchers
        alive = {g(e, "GUID") or e.get("REMOTEID") or "M" + g(e, "MASTERID")
                 for e in ask("Voucher", "GUID,MasterID", co, frm, to)}
    added = changed = deleted = 0
    now = dt.datetime.now().isoformat(" ", "seconds")
    with closing(db()) as c, c:  # one transaction: all saved, or nothing
        for v in new:
            old = c.execute("SELECT alterid, deleted FROM vouchers WHERE company=? AND guid=?", (co, v["guid"])).fetchone()
            if old and old["alterid"] == v["alterid"] and not old["deleted"]: continue
            cols = list(v)
            c.execute(f"INSERT INTO vouchers(company,synced_at,{','.join(cols)}) VALUES(?,?,{','.join('?' * len(cols))}) "
                      f"ON CONFLICT(company,guid) DO UPDATE SET deleted=0, synced_at=excluded.synced_at, "
                      + ",".join(f"{k}=excluded.{k}" for k in cols), (co, now, *v.values()))
            added, changed = added + (not old), changed + bool(old)
        if alive:  # an empty reply is never treated as "everything was deleted"
            gone = [(co, r[0]) for r in c.execute("SELECT guid FROM vouchers WHERE company=? AND deleted=0", (co,))
                    if r[0] not in alive]
            c.executemany("UPDATE vouchers SET deleted=1 WHERE company=? AND guid=?", gone)
            deleted = len(gone)
        last = max([last] + [v["alterid"] for v in new])
        c.execute("INSERT INTO sync_state VALUES(?,?) ON CONFLICT(company) DO UPDATE SET last_alterid=excluded.last_alterid", (co, last))
        if added or changed or deleted:
            total = c.execute("SELECT COUNT(*) FROM vouchers WHERE company=? AND deleted=0", (co,)).fetchone()[0]
            c.execute("INSERT INTO sync_log(at,company,added,changed,deleted,total) VALUES(?,?,?,?,?,?)",
                      (now, co, added, changed, deleted, total))
            print(f"[{now}] {co}: +{added} new, {changed} edited, {deleted} deleted, {total} total")
    return added + changed + deleted

def sync_masters(co, frm, to):
    """Balances are recalculated by Tally, so they are re-read; only rows that differ are written."""
    q = lambda kind, fields: ask(kind, fields, co, frm, to)
    data = {
        "group": [{"n": nm(e), "p": g(e, "PARENT"), "b": num(g(e, "CLOSINGBALANCE")), "rev": g(e, "ISREVENUE") == "Yes"}
                  for e in q("Group", "Name,Parent,ClosingBalance,IsRevenue")],
        "ledger": [{"n": nm(e), "p": g(e, "PARENT"), "o": num(g(e, "OPENINGBALANCE")), "b": num(g(e, "CLOSINGBALANCE"))}
                   for e in q("Ledger", "Name,Parent,OpeningBalance,ClosingBalance")],
        "type": [{"n": nm(e), "p": g(e, "PARENT")} for e in q("VoucherType", "Name,Parent")],
        "stock": [{"n": nm(e), "qty": g(e, "CLOSINGBALANCE"), "v": -num(g(e, "CLOSINGVALUE")), "ov": -num(g(e, "OPENINGVALUE"))}
                  for e in q("StockItem", "Name,Parent,OpeningValue,ClosingBalance,ClosingValue")],
        "bill": [b for b in ({"n": nm(e), "p": g(e, "PARENT"), "b": num(g(e, "CLOSINGBALANCE")), "d": g(e, "BILLDATE")}
                             for e in q("Bills", "Name,Parent,ClosingBalance,BillDate")) if b["b"]],
    }
    period, diff = f"{frm}-{to}", 0
    with closing(db()) as c, c:
        for kind, rows in data.items():
            new, seen = {}, {}
            for r in rows:
                k = f'{r.get("p", "")}|{r["n"]}' if kind == "bill" else r["n"]
                seen[k] = seen.get(k, 0) + 1
                new[f"{k}|{seen[k]}"] = json.dumps(r, sort_keys=True)
            old = dict(c.execute("SELECT key,data FROM masters WHERE company=? AND period=? AND kind=?", (co, period, kind)).fetchall())
            put = [(co, period, kind, k, v) for k, v in new.items() if old.get(k) != v]
            drop = [(co, period, kind, k) for k in old if k not in new]
            c.executemany("INSERT OR REPLACE INTO masters VALUES(?,?,?,?,?)", put)
            c.executemany("DELETE FROM masters WHERE company=? AND period=? AND kind=? AND key=?", drop)
            diff += len(put) + len(drop)
        c.execute("INSERT OR REPLACE INTO meta VALUES(?,?)", (f"ready|{co}|{period}", "1"))
    return diff

def revision():
    return int(get_meta("revision") or 0)

def get_meta(key):
    with closing(db()) as c:
        r = c.execute("SELECT value FROM meta WHERE key=?", (key,)).fetchone()
    return r[0] if r else None

def set_meta(key, value):
    with closing(db()) as c, c:
        c.execute("INSERT OR REPLACE INTO meta VALUES(?,?)", (key, str(value)))

def set_tally(url):
    """Validate, test and save the Tally address typed on the website."""
    global TALLY
    url = (url or "").strip().rstrip("/")
    if not re.fullmatch(r"https?://[\w.\-]+(:\d{1,5})?", url):
        raise ValueError("Enter an address like http://localhost:9000")
    try:
        urllib.request.urlopen(url, timeout=5).read(1)
    except OSError as e:
        raise ValueError(f"Cannot reach Tally at {url}. Is Tally open with its server enabled? ({e})")
    TALLY = url
    set_meta("tally_url", url)
    LAST.clear()

def default_period():
    t = dt.date.today()
    return f"{t.year - (t.month < 4)}0401", t.strftime("%Y%m%d")

def sync(force=False):
    with LOCK:
        try:
            info = company_list()
            if not info: raise RuntimeError("Open a company in Tally.")
            set_meta("companies", json.dumps(list(info)))
            co = ACTIVE.get("co") if ACTIVE.get("co") in info else list(info)[0]
            frm, to = ACTIVE.get("period") or default_period()
            now = time.time()
            reconcile = force or now - LAST.get(("rec", co), 0) >= RECONCILE
            changes = sync_vouchers(co, info[co], reconcile)
            if reconcile: LAST[("rec", co)] = now
            key, mark = ("mst", co, frm, to), g(info[co], "ALTMSTID")
            prev = LAST.get(key)
            if force or changes or not prev or prev[0] != mark or now - prev[1] >= FULL_MASTERS:
                changes += sync_masters(co, frm, to)
                LAST[key] = (mark, now)
            if changes: set_meta("revision", revision() + 1)
            STATE.update(error="", checked=dt.datetime.now().strftime("%H:%M:%S"))
        except Exception as e:
            STATE["error"] = str(e)

def watcher():
    while True:
        sync()
        time.sleep(EVERY)

# ---------- website data, read from SQLite only ----------
def status(co):
    with closing(db()) as c:
        total, seq = c.execute("SELECT COUNT(*), MAX(seq) FROM vouchers WHERE company=? AND deleted=0", (co,)).fetchone()
        log = [dict(r) for r in c.execute("SELECT at,added,changed,deleted,total FROM sync_log WHERE company=? ORDER BY id DESC LIMIT 8", (co,))]
    return {"revision": revision(), "total": total, "lastSeq": seq or 0, "log": log, **STATE}

def payload(co, frm, to):
    companies = json.loads(get_meta("companies") or "[]")
    if co not in companies: co = companies[0] if companies else ""
    ACTIVE.update(co=co, period=(frm, to))
    if not get_meta(f"ready|{co}|{frm}-{to}"):
        sync()
        companies = json.loads(get_meta("companies") or "[]")
        if not co and companies:
            co = companies[0]; ACTIVE["co"] = co
    if not get_meta(f"ready|{co}|{frm}-{to}"):
        raise RuntimeError(STATE["error"] or "No saved data for this period yet.")
    with closing(db()) as c:
        m = {k: [] for k in ("group", "ledger", "type", "stock", "bill")}
        for r in c.execute("SELECT kind,data FROM masters WHERE company=? AND period=?", (co, f"{frm}-{to}")):
            m[r["kind"]].append(json.loads(r["data"]))
        rows = c.execute("SELECT * FROM vouchers WHERE company=? AND deleted=0 AND cancelled=0 AND date<=? "
                         "ORDER BY date DESC, seq DESC", (co, to)).fetchall()
    tm = {t["n"]: t["p"] for t in m["type"]}
    def base(t):
        for _ in range(8):
            if t in tm and tm[t] != t and tm[t] in tm: t = tm[t]
        return t
    history = [{"d": r["date"], "t": r["type"], "base": base(r["type"]), "no": r["number"], "party": r["party"],
                "amt": r["amount"], "items": json.loads(r["items"])} for r in rows]
    return {"companies": companies, "co": co, "groups": m["group"], "ledgers": m["ledger"], "stock": m["stock"],
            "bills": m["bill"], "history": history, "vouchers": [v for v in history if v["d"] >= frm], "status": status(co)}

# ---------- connection test (python tally_app_flask.py --test ["Company"]) ----------
def test_connection():
    i = sys.argv.index("--test") + 1
    co = sys.argv[i] if i < len(sys.argv) and not sys.argv[i].startswith("--") else ""
    print(f"Tally server: {TALLY}")
    try:
        info = company_list()
    except Exception as e:
        sys.exit(f"\nCannot read from Tally.\n  {e}\n\nCheck: Tally is open with a company loaded and its server is on "
                 "(TallyPrime: F1 > Settings > Connectivity > Client/Server configuration > Server or Both, port 9000).")
    if not info: sys.exit("Connected, but no company is open in Tally.")
    print("\nCompanies open in Tally:")
    for n in info: print("  -", n)
    if not co:
        sys.exit(f'\nConnection works. To fetch data run:\n  python {os.path.basename(__file__)} --test "{list(info)[0]}"')
    if co not in info: sys.exit(f"\nCompany '{co}' not found. Use one of the names above, spelled exactly.")
    frm, to = default_period()
    print(f"\nFetching '{co}', period {frm} to {to}:")
    specs = [("Group", "Name,Parent,ClosingBalance,IsRevenue"), ("Ledger", "Name,Parent,OpeningBalance,ClosingBalance"),
             ("StockItem", "Name,Parent,OpeningValue,ClosingBalance,ClosingValue"), ("Bills", "Name,Parent,ClosingBalance,BillDate"),
             ("Voucher", VFIELDS)]
    for kind, fields in specs:
        try:
            rows = ask(kind, fields, co, frm, to)
            first = (nm(rows[0]) or g(rows[0], "VOUCHERNUMBER")) if rows else "-"
            print(f"  {kind:10} {len(rows):>6} records   first: {first}")
        except Exception as e:
            print(f"  {kind:10} failed: {e}")
    print("\nDone. Run without --test to start the website.")

app = Flask(__name__)

@app.before_request
def guard():
    if not PIN:  # block other host names pointing at this PC
        if request.host.split(":")[0] not in ("localhost", "127.0.0.1"):
            return Response("Forbidden", 403)
        return
    want = "Basic " + base64.b64encode(f"tally:{PIN}".encode()).decode()
    if not hmac.compare_digest(request.headers.get("Authorization", ""), want):
        return Response("PIN needed", 401, {"WWW-Authenticate": 'Basic realm="Tally"'})

@app.after_request
def no_cache(resp):
    resp.headers["Cache-Control"] = "no-store"
    return resp

@app.get("/")
def index():
    return Response(HTML, mimetype="text/html")

@app.get("/api/data")
def api_data():
    frm = request.args.get("from", "").replace("-", "")
    to = request.args.get("to", "").replace("-", "")
    if not (re.fullmatch(r"\d{8}", frm) and re.fullmatch(r"\d{8}", to)):
        frm, to = default_period()
    try:
        return jsonify(payload(request.args.get("co", ""), frm, to))
    except Exception as e:
        return Response(str(e), 502)

@app.get("/api/status")
def api_status():
    try:
        return jsonify(status(request.args.get("co", "")))
    except Exception as e:
        return Response(str(e), 502)

@app.get("/api/settings")
def api_settings_get():
    return jsonify(tally=TALLY)

@app.post("/api/settings")
def api_settings_set():
    if request.headers.get("X-Tally-App") != "1":
        return Response("Forbidden", 403)
    try:
        set_tally((request.get_json(silent=True) or {}).get("url", ""))
    except ValueError as e:
        return Response(str(e), 400)
    sync(force=True)
    return jsonify(STATE)

@app.post("/api/sync")
def api_sync():
    if request.headers.get("X-Tally-App") != "1":
        return Response("Forbidden", 403)
    sync(force=True)
    return jsonify(STATE)

if __name__ == "__main__":
    if "--test" in sys.argv:
        test_connection(); sys.exit()
    init_db()
    if "--tally" not in sys.argv and get_meta("tally_url"):
        TALLY = get_meta("tally_url")   # address saved from the website
    threading.Thread(target=watcher, daemon=True).start()
    print(f"Open http://localhost:{PORT}" + (f"  (phone: http://<this-PC-IP>:{PORT}, user tally)" if PIN else ""))
    print(f"Database: {DB}")
    # use_reloader=False so the background sync thread isn't started twice
    app.run(host="0.0.0.0" if PIN else "127.0.0.1", port=PORT, threaded=True, use_reloader=False)
