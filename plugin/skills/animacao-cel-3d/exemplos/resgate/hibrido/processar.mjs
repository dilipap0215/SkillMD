import {loadSculta} from "../ferramentas/node_modules/sculta-3d/lib/index.mjs";
import fs from 'node:fs';
import {fileURLToPath} from 'node:url';
process.chdir(fileURLToPath(new URL('../',import.meta.url)));
const engine=await loadSculta();
let all=JSON.parse(fs.readFileSync("dados/manifesto.json"));
let records=new Map(Object.values(all).map(r=>[r.key,r.ratio]));
let results={};let i=0;
for(const [key,ratio] of records) {
 let session=engine.createSession(), t=performance.now();
 try {
  session.insertAsset('base.obj',fs.readFileSync('originais/'+key+'.obj'));
  let obs=session.eval('parte = load("base.obj") | decimate('+ratio+')',{strict:true});
  let obj=session.exportBytes('obj',{part:'parte'});
  fs.writeFileSync('reduzidos/'+key+'.obj',obj);
  results[key]={ratio,elapsed_ms:performance.now()-t,bytes:obj.length};
 }catch(e){
  results[key]={msg:String(e).slice(0,350)};if(i<4) console.log(results[key]);
 } finally {session.free()}
 ++i;if(i%100===0)console.log(i);
 if(process.argv[2]&&i>=Number(process.argv[2]))break;
}
console.log('result',i,Object.values(results).filter(r=>r.msg).length,process.resourceUsage());
fs.writeFileSync('dados/sculta.json',JSON.stringify(results));
