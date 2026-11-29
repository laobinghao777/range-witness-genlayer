import fs from 'node:fs';
import {execute,state,snapshot,safeError,ROOT} from './scripts/runtime.mjs';
try {
 if(!state.contract)throw Error('Deploy first');
 if(state.transactions.some(x=>x.action==='commit'))throw Error('Demo already started; reconcile instead of resending');
 await execute('commit',['Synthetic support note. Contact demo@example.invalid. Repeat demo@example.invalid. API key: demo_SYNTHETIC_12345. Build version 3.2.',JSON.stringify(['email','access_token'])]);
 await execute('resolve',['1']);
 const result=await snapshot();const record=result.items.find(x=>x.id==='1');
 if(record?.status!=='resolved'||record.result.findings.length!==3||record.result.redacted_text.includes('demo@example.invalid')||record.result.redacted_text.includes('demo_SYNTHETIC_12345')||!record.result.redacted_text.includes('version 3.2'))throw Error('Inspect final result; do not resend');
 fs.writeFileSync(ROOT+'/demo-result.json',JSON.stringify(result,null,2));
 fs.writeFileSync(ROOT+'/deployment.json',JSON.stringify({network:'Bradbury Phase 2',chainId:4221,contract:state.contract,wallet:state.wallet,transactions:result.transactions,netCostGEN:result.netCostGEN},null,2));
 console.log(JSON.stringify(result,null,2));
}catch(e){console.error(safeError(e));process.exitCode=1;}

