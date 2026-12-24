import fs from 'node:fs'
import assert from 'node:assert/strict'
import {key,aggregate,group,opportunities} from './core.mjs'
const cfg=JSON.parse(fs.readFileSync(process.argv[2],'utf8'))
const {market,seller,sku,asin,asOf,weekStart,own,seeds,signals,totals,coverage=[],history=[],limit=100,top=3,excluded=[],remaining=0,reserve=0}=cfg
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
const skip=[asin,...excluded],pool=[...new Set(links.map(x=>x.asin))].filter(x=>x&&!skip.includes(x))
const filtered=signals.filter(x=>pool.includes(x.asin))
const result=aggregate({seeds:links,signals:filtered,existing:[],volumes:[],excluded:skip},()=>[])
const byWord=new Map(coverage.map(x=>[clean(x),x]))
assert.equal(byWord.size,coverage.length,'先按原词核对并合并覆盖证据')
const universe=new Map(result.rows.map(r=>[clean(r),r]))
for(const row of [...own,...coverage]){
 const k=clean(row)
 assert(k)
 if(!universe.has(k))universe.set(k,{word:row.word,asins:[],seeds:[],monthly:[],share:null})
}
const organic=new Map()
for(const row of filtered){
 if(row.related!==true || !(row.share>0 && row.share<=1 && row.natural>0 && row.natural<=1))continue
 const k=clean(row)
 if(!organic.has(k))organic.set(k,new Set())
 organic.get(k).add(row.asin)
}
const cache=new Map
for(const h of history){
 if(h.market!==market||h.granularity!=='week')continue
 const id=clean(h)
 if(!cache.has(id))cache.set(id,new Map)
 const values=cache.get(id)
 for(const [day,n] of Object.entries(h.values)){
   if(!dates.includes(day)||n==null)continue
   if(day>=dates[0]&&h.asOf!==asOf)continue
   assert(Number.isSafeInteger(n)&&n>=0)
   if(values.has(day))assert.equal(values.get(day),n,'Conflicting weeks '+id)
   values.set(day,n)
 }
}
const rawCounts={},rawKeys=new Set
for(const x of filtered){
 const token=JSON.stringify([x.asin,x.word])
 if(rawKeys.has(token))checks.push('原始重复行，核对分页 '+token)
 rawKeys.add(token)
 rawCounts[x.asin]=(rawCounts[x.asin]??0)+1
}
const incomplete=pool.filter(a=>totals[a]==null||(rawCounts[a]??0)!==totals[a])
if(incomplete.length)checks.push('竞品未核齐 '+incomplete.join(','))
const batches=[],items=[],sum=v=>v.every(Number.isFinite)?v.reduce((a,b)=>a+b,0):null
for(const r of universe.values()){
 const k=clean(r),x=byWord.get(k)||{},o=ownMap.get(k)
 const weeks=dates.map(day=>cache.get(k)?.get(day)??null)
 const current=sum(weeks.slice(0,4)),prior=sum(weeks.slice(4))
 const missing=ready?o?(Number.isFinite(o.natural)?o.natural===0:null):true:null
 const high=group(current,prior)==='超过50%'
 const growth=prior>0&&current!=null?current/prior-1:null
 const checked=cfg.adComplete===true||x.checked===true
 const a=x.annual??{}
 const days=(Date.parse(a.to)-Date.parse(a.from))/86400000+1
 const verified=days===365&&a.to<=asOf&&[a.queryChecked,a.entityChecked,a.statusChecked,a.nearChecked,a.attributionChecked].every(v=>v===true)&&!a.incomplete
 const organicAsins=[...(organic.get(k)??[])]
 const tags=opportunities({current,prior,coverage:x,competitorNatural:organicAsins.length>0,missing})
 const shortlist=Boolean(x.designated || (x.relevance==='高' && tags.some(tag=>tag!=='缺失型')))
 let action='观察'
 if(x.exact||a.enabledExact)action='已有精准'
 else if(x.designated)action='指定承接，核对保护'
 else if(x.archive||a.archivedExact)action='旧精准复测待核'
 else if(x.pausedExact||a.pausedExact)action='精准暂停待核'
 else if(x.near||a.near||x.protect)action='复核近似和分流'
 else if(shortlist&&(!checked||!verified))action='一年历史待核'
 else if(!checked)action='待核广告'
 else if(x.relevance!=='高')action='复核相关性'
 else if(shortlist)action='本窗口未见，投前核对'
 else if(x.other)action='已有其他匹配'
 else if(tags.includes('缺失型'))action='缺失词储备'
 if(shortlist&&!verified)checks.push('精准候选年度核查未齐 '+r.word)
 if(weeks.includes(null)&&!cfg.attempted?.includes(k)){
   if(!batches.length||batches.at(-1).length===10)batches.push([])
   batches.at(-1).push(r.word)
 }
 items.push({...r,group:group(current,prior),organicAsins,tags,coverage:x,shortlist,annualVerified:verified,missing,weeks,current,prior,growth,high,action})
}
if(batches.length>remaining-reserve)checks.push('预计额度不足')
console.log(JSON.stringify({scope,dates,ranked,links,pool,rawCounts,normalizedCounts:Object.fromEntries(result.counts),incomplete,checks,batches,points:batches.length,items}))
