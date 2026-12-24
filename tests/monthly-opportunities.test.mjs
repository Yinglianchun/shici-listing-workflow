import test from 'node:test'
import assert from 'node:assert/strict'
import {execFileSync} from 'node:child_process'
import {mkdtempSync, writeFileSync, rmSync} from 'node:fs'
import {tmpdir} from 'node:os'
import {join} from 'node:path'
import {fileURLToPath} from 'node:url'
import {opportunities} from '../skills/amazon-monthly-keyword-opportunities/scripts/core.mjs'

const sqp={source:'SQP',window:'W1',comparable:true,clicks:10,purchases:2,
 marketClicks:100,marketPurchases:10,headroom:true,basis:'购买份额低于对照期'}
const sale={orders:1,querySource:'W1 原词直接订单'}
const tags=(coverage={},extra={})=>opportunities({coverage,...extra})
test('strict volume and growth boundaries',()=>{
 for(const [current,prior] of [[1500,900],[1800,1200],[1801,0],[null,200],[2000,null]])
  assert.deepEqual(tags({},{current,prior}),[])
 assert.deepEqual(tags({},{current:1801,prior:1200}),['增长型'])
})
test('orders require query evidence, not volume',()=>{
 assert.deepEqual(tags(sale),['出单型'])
 assert.deepEqual(tags({orders:2}),[])
})
test('same window, strict CVR and documented headroom',()=>{
 assert.deepEqual(tags({sqp}),['优势型'])
 for(const delta of [{clicks:0},{marketClicks:0},{comparable:false},{purchases:1},{basis:''},{headroom:false}])
  assert.deepEqual(tags({sqp:{...sqp,...delta}}),[])
})
test('weak coverage needs evidence and related organic traffic',()=>{
 const weak={weak:true,weakBasis:'同周排名落后'}
 assert.deepEqual(tags(weak),[])
 assert.deepEqual(tags({weak:true},{competitorNatural:true}),[])
 assert.deepEqual(tags(weak,{competitorNatural:true}),['缺失型'])
})
function run(complete){
 const dir=mkdtempSync(join(tmpdir(),'monthly-'))
 try{
  const input=join(dir,'in.json'),asin='B000000001',asOf='2026-12-19'
  const signals=['Overlap','paid','gap','unrelated'].map(word=>({word,asin,share:0.2,natural:word==='paid'?0:0.6,related:word!=='unrelated'}))
  const values=Object.fromEntries(['2026-11-22','2026-11-29','2026-12-06','2026-12-13','2025-11-23','2025-11-30','2025-12-07','2025-12-14'].map((d,i)=>[d,i<4?400:200]))
  writeFileSync(input,JSON.stringify({market:'US',seller:'sample',sku:'test',asin:'B000000002',asOf,weekStart:'2026-12-13',
   own:[{word:'seed',share:1,natural:1}],ownTotal:1,ownComplete:complete,top:1,limit:1,seeds:[{seed:'seed',asin,rank:1}],signals,totals:{[asin]:4},
   history:[{word:'overlap',market:'US',asOf,granularity:'week',values}],
   coverage:[{word:'  OVERLAP ',...sale,sqp,exact:true},{word:'own only',...sale},{word:'sqp only',sqp},{word:'gap',relevance:'高',checked:true}]}))
  const cli=fileURLToPath(new URL('../skills/amazon-monthly-keyword-opportunities/scripts/monthly.mjs',import.meta.url))
  return new Map(JSON.parse(execFileSync(process.execPath,[cli,input])).items.map(r=>[r.word,r]))
 }finally{rmSync(dir,{recursive:true,force:true})}
}
test('CLI preserves overlapping labels, protected exact, own-only words and independent gap',()=>{
 const rows=run(true)
 assert.equal(rows.size,7)
 assert.deepEqual(rows.get('Overlap').tags,['增长型','出单型','优势型','缺失型'])
 assert.equal(rows.get('Overlap').action,'已有精准')
 assert.deepEqual(rows.get('own only').tags,['出单型'])
 assert.deepEqual(rows.get('sqp only').tags,['优势型'])
 assert.deepEqual(rows.get('paid').tags,[])
 assert.deepEqual(rows.get('unrelated').tags,[])
 assert.equal(rows.get('gap').action,'缺失词储备')
})
test('incomplete pagination blocks inferred gap only',()=>{
 const rows=run(false)
 assert.deepEqual(rows.get('Overlap').tags,['增长型','出单型','优势型'])
 assert.deepEqual(rows.get('gap').tags,[])
})
