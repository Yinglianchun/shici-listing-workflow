import assert from 'node:assert/strict'
export const key=s=>s.trim().replace(/\s+/gu,' ').toLowerCase()
export function group(current,prior){
 if(current==null||prior==null)return '缺报'
 if(!prior)return '去年为零'
 return 2*current>3*prior?'超过50%':'不超过50%'
}
export function aggregate({seeds,signals,existing,volumes,excluded=[]},classify){
 const seedLinks=new Map, words=new Map, seen=new Set, exact=new Set(existing.map(key))
 const add=(map,k,v)=>{if(!map.has(k))map.set(k,new Set);map.get(k).add(v)}
 for(const {asin,seed,rank} of seeds){
   if(!asin)continue
   assert(/^[A-Z0-9]{10}$/.test(asin)&&rank>=1&&Number.isInteger(rank))
   let id=key(seed)+'|'+rank
   assert(!seen.has(id),id);seen.add(id)
   if(!excluded.includes(asin))add(seedLinks,asin,seed)
 }
 const counts=new Map
 for(const {asin,word,share,monthly} of signals){
   if(excluded.includes(asin))continue
   assert(seedLinks.has(asin),asin)
   const k=key(word);assert(k)
   if(!words.has(k))words.set(k,{word,asins:new Set,seed:new Set,monthly:new Set,share:null})
   const w=words.get(k)
   if(!w.asins.has(asin))counts.set(asin,(counts.get(asin)||0)+1)
   w.asins.add(asin)
   if(share!=null){assert(Number.isFinite(share));w.share=Math.max(w.share??0,share)}
   if(monthly!=null){assert(Number.isFinite(monthly)&&monthly>=0);w.monthly.add(monthly)}
   for(const seed of seedLinks.get(asin))w.seed.add(seed)
 }
 const search=new Map
 for(const {word,current,prior} of volumes){
   let k=key(word)
   if(!search.has(k))search.set(k,{current:null,prior:null})
   let v=search.get(k)
   for(let [field,n] of Object.entries({current,prior})){
     if(n==null)continue
     assert(Number.isFinite(n)&&n>=0)
     assert(v[field]==null||v[field]===n,k+' '+field+' 冲突')
     v[field]=n
   }
 }
 const rows=[]
 for(const [k,w] of words){
   const {current=null,prior=null}=search.get(k)??{}
   const [relevance,basis]=classify(k)
   rows.push({word:w.word,current,prior,group:group(current,prior),existing:exact.has(k),relevance,basis,asins:[...w.asins],seeds:[...w.seed],share:w.share,monthly:[...w.monthly]})
 }
 return {rows,counts,seedLinks}
}

export function opportunities({current,prior,coverage,competitorNatural,missing}) {
 const tags=[]
 const x=coverage
 if(current>1500 && group(current,prior)==='超过50%')tags.push('增长型')
 if(Number.isSafeInteger(x.orders) && x.orders>0 && x.querySource?.trim())tags.push('出单型')
 const s=x.sqp
 if(s?.comparable===true && s.source?.trim() && s.window?.trim() &&
    [s.clicks,s.purchases,s.marketClicks,s.marketPurchases].every(n=>Number.isSafeInteger(n)&&n>=0) &&
    s.marketClicks>=s.clicks && s.clicks>0 && s.marketPurchases>=s.purchases &&
    s.purchases*s.marketClicks>s.marketPurchases*s.clicks &&
    s.headroom===true && s.basis?.trim())tags.push('优势型')
 if(competitorNatural && (missing===true || (x.weak===true && x.weakBasis?.trim())))tags.push('缺失型')
 return tags
}
