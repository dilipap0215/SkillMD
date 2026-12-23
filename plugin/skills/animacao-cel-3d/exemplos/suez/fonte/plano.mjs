import {canal} from "./canal.mjs"
import {stage} from './palco.mjs'
import {vigia} from './vigia.mjs'
const args=process.argv.slice(2)
for(const f of (args[0]==='render'?Array.from({length:72},(_,j)=>j):args.map(Number))){
 let s=stage()
 canal(s,f);vigia(s,f)
 s.render('build/f'+String(f).padStart(4,'0'),[0,20,62].includes(f))
 if(f%12===0)console.log(f)
}
