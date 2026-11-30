import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {inspect,packet} from './review-model.mjs';
const data=JSON.parse(readFileSync(new URL('../site-v2/cases.json',import.meta.url)));let count=0;
for(const item of data.cases)for(const total of [false,true])for(const unique of [false,true])for(const reference of [false,true]){
  const requirements={total,unique,reference},v=inspect(data,item.id,requirements);
  assert.equal(v.consistent,item.oracle.consistent);assert.equal(v.total,item.oracle.pre_feasible&&item.oracle.exists);assert.equal(v.unique,item.oracle.pre_feasible&&item.oracle.unique);assert.equal(v.reference,item.oracle.pre_feasible&&item.oracle.intention_agrees);
  assert.equal(v.passes,item.oracle.pre_feasible&&item.oracle.consistent&&(!total||item.oracle.exists)&&(!unique||item.oracle.unique)&&(!reference||item.oracle.intention_agrees));
  for(const verdict of ['approve','changes','defer']){const result=packet(data,{id:item.id,requirements,verdict,notes:'review'},'source-sha');assert.deepEqual(result.fixture,item);assert.equal(result.reviewer_verdict,verdict);}
  count++;
}
const req={total:true,unique:true,reference:false};assert.equal(inspect(data,'priority__different_intent',req).passes,true);assert.equal(inspect(data,'priority__different_intent',{...req,reference:true}).passes,false);
assert.equal(inspect(data,'priority__vacuous',req).legal_inputs,0);assert.equal(inspect(data,'priority__input_hole',req).witness.x,4);assert.equal(inspect(data,'priority__contradiction',req).consistent,false);
assert.throws(()=>inspect(data,'missing',req));assert.throws(()=>inspect(data,'priority__complete',{}));assert.throws(()=>packet(data,{id:'priority__complete',requirements:req,verdict:null,notes:''},'sha'));
console.log(JSON.stringify({pass:true,checklistCombinations:count,reviewVerdicts:count*3,invalidCases:3,distinctNegativeControls:true}));
