import assert from 'node:assert/strict'
import {key} from './core.mjs'

// A ranked competitor is a candidate, not a request to query that ASIN.
export function selectPool(links, skip, cfg) {
  const candidates = [...new Set(links.map(x => x.asin))].filter(a => a && !skip.includes(a))
  const pool = [...new Set(cfg.selectedAsins ?? [])]
  const target = cfg.targetCount ?? 10
  assert(Number.isSafeInteger(target) && target > 0)
  assert(pool.length <= target || cfg.fullResearch === true, '请按本轮指定数量核对竞品名单')
  for (const id of pool) {
    assert(/^[A-Z0-9]{10}$/.test(id) && !skip.includes(id), '无效或本品家族 ASIN '+id)
    assert(!links.length || candidates.includes(id), '来源不在本轮候选中 '+id)
  }
  return {candidates,pool,target,asinText:pool.join('\n')}
}

export function decision(x) {
  if (x.excluded === true || x.relevance === '低') return '预筛排除'
  if (['高','中'].includes(x.relevance)) return '相关'
  if (x.relevance === '待核' && x.researchReason?.trim()) return '待核补证'
  return '待筛'
}

// Compute savings as a difference of rounded batch counts, never one request per word.
export function forecast(items, cfg) {
  const {batchSize=10,pointsPerBatch=1,reserve=0,remaining,otherQueries=[]}=cfg
  assert(Number.isSafeInteger(batchSize) && batchSize>0 && batchSize<=10)
  assert(Number.isFinite(pointsPerBatch) && pointsPerBatch>=0)
  assert(Number.isFinite(reserve) && reserve>=0)
  const attempted = new Set((cfg.attempted??[]).map(key))
  const counts = {unique:items.length,excluded:0,deferred:0,eligible:0,reused:0,partial:0,sourceMissing:0}
  const pendingWords=[]
  for (const item of items) {
    const valid = item.weeks.filter(Number.isFinite).length
    const included = cfg.fullResearch===true || !['预筛排除','待筛'].includes(item.screen)
    if (!included) {
      counts[item.screen==='预筛排除'?'excluded':'deferred']++
      item.query = valid===8 ? '已有数据，保留原分组' : item.screen+'，未查量'
      continue
    }
    counts.eligible++
    if (valid===8) {
      counts.reused++
      item.query='复用完整八周'
    } else if (attempted.has(key(item.word))) {
      counts.sourceMissing++
      item.query='源数据缺周，不重复请求'
    } else {
      if (valid) counts.partial++
      pendingWords.push(item.word)
      item.query='需补查'
    }
  }
  const calls = n => Math.ceil(n/batchSize)
  // Compare against querying every unique word, with no cache or prefilter.
  const baseline=calls(items.length), selected=calls(counts.eligible)
  const afterReuse=calls(counts.eligible-counts.reused), needed=calls(pendingWords.length)
  const history={...counts, need:pendingWords.length, batchSize, pointsPerBatch,
    baselineCalls:baseline, estimatedMcpCalls:needed, estimatedPoints:needed*pointsPerBatch,
    filteredCalls:baseline-selected, reusedCalls:selected-afterReuse,
    avoidedRetries:afterReuse-needed, savedCalls:baseline-needed,
    savedPoints:(baseline-needed)*pointsPerBatch}
  // Other stages are optional. Missing prices or page counts stay unknown.
  const stages=otherQueries.map(({name,baselineCalls,plannedCalls,pointsPerCall,reused=null})=>{
    const known=v=>Number.isSafeInteger(v)&&v>=0
    const priced=Number.isFinite(pointsPerCall)&&pointsPerCall>=0
    const savedCalls=known(baselineCalls)&&known(plannedCalls)?baselineCalls-plannedCalls:null
    return {name,reused,estimatedMcpCalls:known(plannedCalls)?plannedCalls:null,
      estimatedPoints:plannedCalls===0?0:known(plannedCalls)&&priced?plannedCalls*pointsPerCall:null,
      savedCalls,savedPoints:savedCalls===0?0:savedCalls!=null&&priced?savedCalls*pointsPerCall:null}
  })
  const total={}
  for (const name of ['estimatedMcpCalls','estimatedPoints','savedCalls','savedPoints']) {
    const values=[history,...stages].map(s=>s[name])
    total[name]=values.every(Number.isFinite)?values.reduce((a,b)=>a+b,0):null
  }
  const available=Number.isFinite(remaining)?Math.max(0,remaining-reserve):null
  const gap=available==null||total.estimatedPoints==null?null:Math.max(0,total.estimatedPoints-available)
  return {history,stages,total,available,gap,pendingWords}
}
