import fs from 'node:fs'
import {selectPool,decision,forecast} from './plan.mjs'
import assert from 'node:assert/strict'
import {key,aggregate} from './core.mjs'
const cfg=JSON.parse(fs.readFileSync(process.argv[2],'utf8').replace(/^\uFEFF/,''))
const {market,seller,sku,asin,asOf,weekStart,own=[],seeds=[],signals=[],totals={},coverage=[],history=[],limit=100,top=3,excluded=[]}=cfg
for(const arg of [market,seller,sku,asin,asOf,weekStart])assert(arg,'Missing scope')
const shift=n=>new Date(Date.parse(weekStart+'T00:00:00Z')+86400000*n).toISOString().slice(0,10)
assert(new Date(weekStart+'T00:00:00Z').getUTCDay()===0&&shift(6)<=asOf,'Use a complete Sunday–Saturday week')
const dates=[-21,-14,-7,0,-385,-378,-371,-364].map(shift)
const scope=JSON.stringify([market,seller,sku,asin,asOf,weekStart])
const checks=[],clean=x=>key(x.word)
const ownMap=new Map(own.map(x=>[clean(x),x]))
const valid=x=>Number.isFinite(x.share)&&Number.isFinite(x.natural)
const ready=ownMap.size===cfg.ownTotal&&own.length===cfg.ownTotal&&cfg.ownComplete===true
if(!ready)checks.push('本品分页未核齐，暂停缺失判定')
const ranked=own.filter(x=>valid(x)&&x.natural>0&&x.share>0).map(x=>({...x,contribution:x.share*x.natural})).sort((x,y)=>y.contribution-x.contribution).slice(0,limit)
if(ranked.length<limit)checks.push('可用自然贡献词不足目标数量')
const links=seeds.filter(x=>ranked.some(s=>clean(s)===key(x.seed))&&x.rank>=1&&x.rank<=top)
for(const r of ranked){
 const l=links.filter(x=>key(x.seed)===clean(r))
 if(new Set(l.map(x=>x.rank)).size!==top||new Set(l.map(x=>x.asin)).size!==top)checks.push('来源不足 '+r.word)
}
const skip=[asin,...excluded]
const selection=selectPool(links,skip,cfg)
const {pool}=selection
if(!pool.length)checks.push('请先核图选定竞品子 ASIN')
if(pool.length && pool.length<selection.target)checks.push('入选不足目标，按实交付并说明缺口')
const filtered=signals.filter(x=>pool.includes(x.asin))
const result=aggregate({seeds:links,signals:filtered,existing:[],volumes:[],excluded:skip,selectedAsins:pool},()=>[])
const byWord=new Map(coverage.map(x=>[clean(x),x]))
assert(byWord.size===coverage.length,'同一原词的筛选结论重复，请先核实')
const cache=new Map
for(const h of history){
 if(h.market!==market||h.granularity!=='week')continue
 const id=clean(h)
 if(!cache.has(id))cache.set(id,new Map)
 const values=cache.get(id)
 for(const [day,n] of Object.entries(h.values)){
   if(!dates.includes(day)||n==null)continue
   if(day>=dates[0]&&h.asOf!==asOf&&h.verified!==true)continue
   assert(Number.isSafeInteger(n)&&n>=0)
   if(values.has(day))assert.equal(values.get(day),n,'Conflicting weeks '+id)
   values.set(day,n)
 }
}
const rawCounts={},rawKeys=new Set,duplicatePages=new Set
for(const x of filtered){
 const token=JSON.stringify([x.asin,clean(x)])
 if(rawKeys.has(token)){duplicatePages.add(x.asin);checks.push('原始重复行，核对分页 '+token)}
 rawKeys.add(token)
 rawCounts[x.asin]=(rawCounts[x.asin]??0)+1
}
const incomplete=pool.filter(a=>duplicatePages.has(a)||totals[a]==null||(rawCounts[a]??0)!==totals[a])
if(incomplete.length)checks.push('竞品未核齐 '+incomplete.join(','))
const items=[],sum=v=>v.every(Number.isFinite)?v.reduce((a,b)=>a+b,0):null
for(const r of result.rows){
 const k=clean(r),x=byWord.get(k)||{},o=ownMap.get(k)
 const weeks=dates.map(day=>cache.get(k)?.get(day)??null)
 const current=sum(weeks.slice(0,4)),prior=sum(weeks.slice(4))
 const missing=ready?o?(Number.isFinite(o.natural)?o.natural===0:null):true:null
 const high=prior>0&&current!=null&&2*current>3*prior
 const growth=prior>0&&current!=null?current/prior-1:null
 const checked=cfg.adComplete===true||x.checked===true
 const a=x.annual??{}
 const days=(Date.parse(a.to)-Date.parse(a.from))/86400000+1
 const verified=days===365&&a.to<=asOf&&[a.queryChecked,a.entityChecked,a.statusChecked,a.nearChecked,a.attributionChecked].every(v=>v===true)&&!a.incomplete
 const screen=decision(x)
 if(screen==='预筛排除'&&!x.basis?.trim())checks.push('补充排除理由 '+r.word)
 const relevant=x.relevance==='高' && x.excluded!==true
 const growthCandidate=relevant&&high&&current>1500
 const orderCandidate=relevant&&Number.isInteger(x.orders)&&x.orders>=2
 const advantageCandidate=relevant&&x.advantage===true
 const shortlist=(x.designated===true && !['预筛排除','待筛'].includes(screen) && !x.excluded)||growthCandidate||orderCandidate||advantageCandidate
 let action='观察'
 if(x.excluded===true || x.relevance==='低')action='预筛排除'
 else if(screen==='待筛')action='本地筛选待核'
 else if(x.exact||a.enabledExact)action='已有精准'
 else if(x.designated)action='指定承接，核对保护'
 else if(x.archive||a.archivedExact)action='旧精准复测待核'
 else if(x.pausedExact||a.pausedExact)action='精准暂停待核'
 else if(x.near||a.near||x.protect)action='复核近似和分流'
 else if(shortlist&&(!checked||!verified))action='一年历史待核'
 else if(!checked)action='待核广告'
 else if(x.relevance!=='高')action='复核相关性'
 else if(x.other)action='已有其他匹配'
 else if(shortlist)action='本窗口未见，投前核对'
 else if(missing==null)action='自然覆盖待核'
 else if(missing&&r.asins.some(id=>incomplete.includes(id)))action='竞品分页待核'
 else if(missing)action='缺失词储备'
 if(shortlist&&!verified)checks.push('精准候选年度核查未齐 '+r.word)
 items.push({...r,relevance:x.relevance,basis:x.basis,screen,coverage:x,shortlist,growthCandidate,orderCandidate,advantageCandidate,annualVerified:verified,missing,weeks,current,prior,growth,high,action})
}
const estimate=forecast(items,cfg)
const {history:cost,pendingWords,gap}=estimate
if(cost.deferred)checks.push('未筛或待核无补查依据，已暂缓 '+cost.deferred+' 词')
if(gap>0)checks.push('预计额度不足')
const manual=cfg.allowMcp!==true
const waiting=!pool.length||incomplete.length>0||cfg.gapReportPending===true
const handoff={...selection,manual,waiting,missingReports:incomplete,gapReportPending:cfg.gapReportPending===true}
const batches=[]
if(!manual && !waiting && gap===0){
 for(let i=0;i<pendingWords.length;i+=cost.batchSize)batches.push(pendingWords.slice(i,i+cost.batchSize))
}
if(pendingWords.length && !batches.length)checks.push(manual?'仅预估，未开启 MCP 补查':waiting?'等待回传资料':'核实余额与预计费用后再补查')
const points=batches.length*cost.pointsPerBatch
console.log(JSON.stringify({scope,dates,ranked,links,pool,handoff,rawCounts,normalizedCounts:Object.fromEntries(result.counts),incomplete,checks,estimate,batches,points,items}))
