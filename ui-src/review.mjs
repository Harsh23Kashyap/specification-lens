import {inspect,packet} from './review-model.mjs';
const $=id=>document.getElementById(id);
const state={id:'priority__two_choices',requirements:{total:true,unique:true,reference:false},verdict:null,notes:''};
const sha=document.querySelector('meta[name="evidence-sha256"]').content;
let data,events;
function render(){
  const item=data.cases.find(c=>c.id===state.id),v=inspect(data,state.id,state.requirements);
  $('review-case').value=state.id;$('notes').value=state.notes;
  for(const k of ['total','unique','reference'])$(k).checked=state.requirements[k];
  document.querySelectorAll('[data-verdict]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.verdict===state.verdict)));
  $('case-description').textContent=`${item.title} · ${item.variant_label} · ${item.split==='test'?'held-out':'development'} · explicit inputs and outputs 0–8`;
  $('source').textContent=item.source;$('kind').textContent=v.kind;
  $('gate').textContent=v.passes?'Meets your finite review checklist. This is not an implementation proof.':'Does not meet your finite review checklist. Inspect the obligation evidence before recording a verdict.';
  $('intention').textContent=v.legal_inputs===0?'Empty input domains cannot establish useful total behavior.':v.unique&&v.total&&!v.reference?'The contract is unique and total but differs from the separately authored reference. Determinacy cannot establish intended behavior.':'Reference agreement is a separate authored comparison, not a human-intention inference.';
  const obligations=[['Nonempty legal domain',v.legal_inputs>0?`${v.legal_inputs}/81 inputs`:'0/81 inputs','Always required'],['Any allowed output',v.consistent?'At least one satisfying input/output':'No satisfying input/output','Always required'],['Pointwise totality',!v.legal_inputs?'Vacuous; no legal input':v.total?'Every legal input has output':'At least one legal input has no output',state.requirements.total?'Required':'Optional'],['Determinacy',!v.legal_inputs?'Vacuous; no legal input':v.unique?'At most one output per legal input':'Multiple outputs at a legal input',state.requirements.unique?'Required':'Optional'],['Authored reference agreement',!v.legal_inputs?'Not meaningful on empty domain':v.reference?'Exactly the authored reference at every legal input':'Differs from the authored reference',state.requirements.reference?'Required':'Optional']];
  $('obligations').replaceChildren();for(const cells of obligations){const tr=document.createElement('tr');cells.forEach((text,i)=>{const td=document.createElement(i===0?'th':'td');if(i===0)td.scope='row';td.textContent=text;tr.append(td);});$('obligations').append(tr);}
  const w=v.witness;$('witness').textContent=w?`Representative saved input: x=${w.x}, y=${w.y}. Permitted outputs: ${w.outputs.length?w.outputs.join(', '):'none'}. Authored reference: ${w.intended}.`:'No legal input: the precondition is infeasible within the explicitly declared domain.';
  $('native').textContent=v.native_best?`Native best displayed (up to 3): (${v.native_best.join(', ')}), numeric cost ${v.native_cost}.`:'No native ambiguity witness. This alone does not establish domain feasibility, totality or intention.';
  $('canonical').textContent=v.canonical?`Canonical minimum: (${v.canonical.join(', ')}), numeric cost ${v.canonical_cost}.`:`Added search: ${item.extension.status.replaceAll('_',' ')}. Native incomplete checks: ${v.native_incomplete}.`;
  $('export').disabled=!state.verdict;$('status').textContent=state.verdict?`Reviewer verdict recorded: ${state.verdict}. Export includes the checklist, source and all saved evidence.`:'Choose a reviewer verdict to export this contract review.';
}
function mount(){
  events?.abort();events=new AbortController();const opt={signal:events.signal};if(!data)return;
  $('review-case').replaceChildren(...data.cases.map(c=>{const o=document.createElement('option');o.value=c.id;o.textContent=`${c.title} / ${c.variant_label}`;return o;}));
  document.querySelectorAll('#task input,#task select,#task textarea,#task button').forEach(e=>e.disabled=false);
  $('review-case').addEventListener('change',()=>{state.id=$('review-case').value;state.verdict=null;state.notes='';render();},opt);
  for(const k of ['total','unique','reference'])$(k).addEventListener('change',()=>{state.requirements[k]=$(k).checked;state.verdict=null;render();},opt);
  document.querySelectorAll('[data-verdict]').forEach(b=>b.addEventListener('click',()=>{state.verdict=b.dataset.verdict;render();},opt));
  $('notes').addEventListener('input',()=>state.notes=$('notes').value,opt);
  $('reset').addEventListener('click',()=>{Object.assign(state,{id:'priority__two_choices',requirements:{total:true,unique:true,reference:false},verdict:null,notes:''});render();},opt);
  $('export').addEventListener('click',()=>{try{const value=packet(data,state,sha);const url=URL.createObjectURL(new Blob([JSON.stringify(value,null,2)+'\n'],{type:'application/json'}));const a=document.createElement('a');a.href=url;a.download='specification-review.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);$('status').textContent='Finite contract review downloaded with source and original witness evidence.';}catch(e){$('status').textContent=e.message;}},opt);render();
}
async function load(){
  events?.abort();data=null;$('error').hidden=true;$('status').textContent='Loading checksum-verified saved relations…';document.querySelectorAll('#task input,#task select,#task textarea,#task button').forEach(e=>e.disabled=true);$('retry').disabled=true;
  try{const response=await fetch('cases.json',{signal:AbortSignal.timeout(15000)});if(!response.ok)throw Error(`Saved evidence returned HTTP ${response.status}.`);const bytes=await response.arrayBuffer();if(bytes.byteLength>2e6)throw Error('Evidence exceeds the expected size.');const hash=[...new Uint8Array(await crypto.subtle.digest('SHA-256',bytes))].map(v=>v.toString(16).padStart(2,'0')).join('');if(hash!==sha)throw Error('Evidence checksum mismatch.');const value=JSON.parse(new TextDecoder().decode(bytes));if(value.cases.length!==48||value.cases.some(c=>c.oracle.rows.length!==81))throw Error('Incomplete relation export.');data=value;mount();}catch(e){$('error').hidden=false;$('error').textContent=e.message;$('status').textContent='Evidence unavailable. Reload to try again.';}finally{$('retry').disabled=false;}
}
document.addEventListener('ui-content-restored',mount);
document.addEventListener('click',e=>{if(e.target.closest('#open-task'))$('task').open=true;if(e.target.closest('#retry'))load();if(e.target.closest('#theme')){const dark=document.documentElement.dataset.theme!=='dark';document.documentElement.dataset.theme=dark?'dark':'light';$('theme').textContent=dark?'Light theme':'Dark theme';}});load();
