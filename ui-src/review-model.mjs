export function inspect(data,id,requirements){
  const item=data.cases.find(c=>c.id===id);
  if(!item||!requirements||['total','unique','reference'].some(k=>typeof requirements[k]!=='boolean'))throw Error('Select a saved contract and explicit review requirements.');
  const legal=item.oracle.rows.filter(r=>r.outputs!==null);
  const hole=legal.find(r=>r.outputs.length===0);
  const ambiguous=legal.find(r=>r.outputs.length>1);
  const mismatch=legal.find(r=>r.outputs.length!==1||r.outputs[0]!==r.intended);
  const consistent=legal.some(r=>r.outputs.length>0);
  const total=legal.length>0&&!hole,unique=legal.length>0&&!ambiguous;
  const reference=legal.length>0&&!mismatch;
  const passes=legal.length>0&&consistent&&(!requirements.total||total)&&(!requirements.unique||unique)&&(!requirements.reference||reference);
  return {id,legal_inputs:legal.length,consistent,total,unique,reference,passes,requirements:{...requirements},kind:!legal.length?'Empty legal domain':!consistent?'No output at any legal input':hole?'Legal input without an output':ambiguous?'Multiple permitted outputs':!reference?'Unique and total, different authored reference':'Unique and total, matches authored reference',witness:!legal.length?null:hole||ambiguous||mismatch||legal[0],native_best:item.native_best,canonical:item.extension.witness||null,native_cost:item.native_best?item.native_best.reduce((a,b)=>a+b,0):null,canonical_cost:item.extension.status==='optimal'?item.extension.cost:null,native_incomplete:item.incomplete};
}
export function packet(data,state,sha){
  if(!['approve','changes','defer'].includes(state.verdict)||typeof state.notes!=='string'||state.notes.length>1000)throw Error('Record a review verdict; notes must be 1,000 characters or fewer.');
  return {application:'Specification Lens finite contract review',scope:'Reader review of recorded finite relations on integers 0–8. No solver, new proof, repair or human-intention guarantee.',dataset_sha256:sha,reviewer_verdict:state.verdict,reviewer_notes:state.notes,review:inspect(data,state.id,state.requirements),fixture:data.cases.find(c=>c.id===state.id)};
}
