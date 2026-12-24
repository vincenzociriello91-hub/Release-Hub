import {readFileSync} from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import assert from 'node:assert/strict';
const out=process.argv[2];
for(const [rel,prefix,version] of [
 ['apps/assistente-banco','assistentebanco-hub-','1.14.0'],
 ['apps/tavolo-avventura','tavoloavventura-hub-public-','4.9.14'],
 ['apps/tavolo-avventura/prova','tavoloavventura-hub-prova-','4.9.14']]){
  const old=prefix+'older', current=prefix+version;
  const unrelated=['assistentebanco-1.14.0','tavoloavventura-4.9.14','ta-avvisi','unrelated','different-app-hub-old'];
  const all=[old,current,...unrelated];
  const deleted=[],handlers={};
  const self={registration:{scope:'https://example.test/Release-Hub/'+rel+'/'},addEventListener:(k,v)=>handlers[k]=v,clients:{claim:async()=>{}},skipWaiting:async()=>{}};
  vm.runInNewContext(readFileSync(path.join(out,rel,'sw.js'),'utf8'),{self,caches:{keys:async()=>all,delete:async k=>{deleted.push(k);return true;}},URL,Promise,Request,Response,console});
  let done;handlers.activate({waitUntil:p=>{done=p;}});await done;
  assert.deepEqual(deleted,[old]);console.log('PASS isolated cache cleanup:',rel);
}
