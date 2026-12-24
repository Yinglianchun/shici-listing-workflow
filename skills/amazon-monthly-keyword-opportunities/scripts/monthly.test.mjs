import test from 'node:test'
import assert from 'node:assert/strict'
import {execFileSync} from 'node:child_process'
import {mkdtempSync,writeFileSync,unlinkSync,rmdirSync} from 'node:fs'
import {tmpdir} from 'node:os'
import {join} from 'node:path'
import {fileURLToPath} from 'node:url'
import {forecast,selectPool} from './plan.mjs'

const ids=Array.from({length:10},(_,i)=>'B00000000'+i)
const asin=ids[0]
const words=['Gold frame','Gray lenses','Kids','Pilot','Aviator','Market','Test','Wrong fit']
const input={
  market:'US',seller:'demo',sku:'test',asin:'B000000010',asOf:'2026-12-19',weekStart:'2026-12-13',
  selectedAsins:[asin],targetCount:1,remaining:50,ownTotal:0,ownComplete:true,
  signals:words.map(word=>({asin,word})),totals:{[asin]:8},
  coverage:[
    {word:'gold  FRAME',relevance:'高'}, {word:words[1],relevance:'中'},
    {word:'Kids',relevance:'低',basis:'成人款'}, {word:'Pilot',relevance:'待核'},
    {word:'Aviator',relevance:'待核',researchReason:'确认该框型的季节需求'},
    {word:'Market',relevance:'高'}, {word:'Test',relevance:'高'},
    {word:'Wrong fit',excluded:true,basis:'尺寸冲突',relevance:'高',orders:2}],
  attempted:['TEST']
}
function run(overrides={}){
  const dir=mkdtempSync(join(tmpdir(),'monthly-')),file=join(dir,'input.json')
  try {
    writeFileSync(file,JSON.stringify({...input,...overrides}))
    return JSON.parse(execFileSync(process.execPath,[fileURLToPath(new URL('./monthly.mjs',import.meta.url)),file],{encoding:'utf8'}))
  } finally {unlinkSync(file);rmdirSync(dir)}
}

test('Only selected competitors enter the handoff and return one ASIN per line',()=>{
  const links=[...ids,asin,input.asin].map(asin=>({asin}))
  assert.deepEqual(selectPool(links,[input.asin],{}).pool,[])
  const r=selectPool(links,[input.asin],{selectedAsins:[...ids,asin]})
  assert.equal(r.asinText,ids.join('\n'))
  assert.equal(r.candidates.length,10)
  assert.throws(()=>selectPool(links,[input.asin],{selectedAsins:[input.asin]}))
  assert.throws(()=>selectPool(links,[],{selectedAsins:[...ids,input.asin]}))
  assert.equal(run({selectedAsins:[]}).items.length,0)
})
test('Manual handoff shows estimate only, no batches, no billed points',()=>{
  const r=run()
  assert.deepEqual(r.batches,[])
  assert.equal(r.points,0)
  assert.equal(r.handoff.asinText,asin)
  assert.equal(r.estimate.history.estimatedMcpCalls,1)
  assert.equal(r.estimate.history.excluded,2)
  assert.equal(r.estimate.history.deferred,1)
  assert.equal(r.estimate.history.sourceMissing,1)
  assert.equal(r.items.length,8)
  assert.deepEqual(r.estimate.pendingWords,['Gold frame','Gray lenses','Aviator','Market'])
  assert.equal(r.items.at(-1).shortlist,false)
})
test('Full research changes scope but not permission',()=>{
  const r=run({fullResearch:true})
  assert.equal(r.estimate.history.need,7)
  assert.equal(r.items[2].screen,'预筛排除')
  assert.equal(r.batches.length,0)
  assert.equal(r.items.at(-1).shortlist,false)
})
test('Only confirmed and affordable calls after reports are ready',()=>{
  for(const change of [{remaining:0},{remaining:2,reserve:2},{remaining:undefined},{totals:{}},{gapReportPending:true}]){
    assert.equal(run({allowMcp:true,...change}).batches.length,0)
  }
  const r=run({allowMcp:true,batchSize:3,pointsPerBatch:2})
  assert.deepEqual(r.batches,[['Gold frame','Gray lenses','Aviator'],['Market']])
  assert.equal(r.points,4)
})
test('Keep excluded words, reuse eight weeks and never treat a missing week as zero',()=>{
  const {dates}=run()
  const history=['Gold frame','Kids','Gray lenses','Market'].map(word=>({
    market:word==='Market'?'CA':'US',granularity:'week',word,verified:true,
    values:Object.fromEntries(dates.slice(0,word==='Gray lenses'?7:8).map((d,i)=>[d,i<4?500:200]))}))
  const r=run({history,allowMcp:true})
  assert.equal(r.estimate.history.reused,1)
  assert.equal(r.estimate.history.partial,1)
  assert.equal(r.items[0].growthCandidate,true)
  assert.equal(r.items[2].high,true)
  assert.equal(r.items[2].shortlist,false)
  assert.equal(r.items[1].growth,null)
  assert.deepEqual(r.batches,[['Gray lenses','Aviator','Market']])
})
test('2000 words and 80 percent excluded save 160 ten-word batches',()=>{
  const rows=Array.from({length:2000},(_,n)=>({word:String(n),weeks:Array(8).fill(null),screen:n<400?'相关':'预筛排除'}))
  const r=forecast(rows,{pointsPerBatch:1})
  assert.equal(r.total.estimatedMcpCalls,40)
  assert.equal(r.total.savedPoints,160)
  rows.slice(0,21).forEach(r=>r.weeks.fill(1))
  const next=forecast(rows,{pointsPerBatch:2})
  assert.equal(next.history.reusedCalls,2)
  assert.equal(next.total.estimatedMcpCalls,38)
  assert.equal(next.total.savedPoints,324)
})
test('Manual pages and unknown fees are separate from history',()=>{
  const manual={name:'反查',baselineCalls:20,plannedCalls:0,pointsPerCall:3}
  const r=forecast([],{otherQueries:[manual]})
  assert.equal(r.total.savedPoints,60)
  assert.equal(r.total.estimatedMcpCalls,0)
  const u=forecast([],{otherQueries:[{name:'缺失词',plannedCalls:4}]})
  assert.equal(u.total.estimatedPoints,null)
  assert.equal(u.total.savedPoints,null)
})
