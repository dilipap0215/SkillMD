import {loadSculta} from '../ferramentas/node_modules/sculta-3d/lib/index.mjs'
import fs from 'node:fs'
const engine=await loadSculta()
export const R=(seed)=>()=>((seed=(1664525*seed+1013904223)>>>0)/4294967296)
export const clamp=t=>Math.max(0,Math.min(1,t)), mix=(a,b,t)=>a+(b-a)*t,ease=t=>clamp(t)**2*(3-2*clamp(t))
const n=x=>+x.toFixed(4), pt=(x,y)=>'('+n((x-360)/12.8)+','+n((640-y)/12.8)+')'
let cache={}
export function path(str){
 if(cache[str])return cache[str]
 let t=str.match(/[-.\d]+|[QC]/g),i=0,xy=()=>[+t[i++],+t[i++]],v=[xy()]
 while(i<t.length){
  if(!['Q','C'].includes(t[i])){v.push(xy());continue}
  let w=t[i++],a=v.at(-1),b=xy(),c=xy(),d=w=='C'?xy():null
  for(let j=1;j<=9;j++){
   let r=j/9,s=1-r
   v.push([0,1].map(k=>d?s*s*s*a[k]+3*s*s*r*b[k]+3*s*r*r*c[k]+r*r*r*d[k]:s*s*a[k]+2*s*r*b[k]+r*r*c[k]))
  }
 }
 return cache[str]=v
}
export function stage(){
 let code=['fundo=box(136,136,0.2)|move(0,0,-200)|color(0.56,0.81,0.94)']
 let A=[1,0,0,1,0,0],depth=0
 function group(x,y,s,rad,fn,sy=s){
  const [a,b,c,d,u,v]=A,old=A,co=Math.cos(rad),si=Math.sin(rad)
  A=[s*(a*co+c*si),s*(b*co+d*si),sy*(c*co-a*si),sy*(d*co-b*si),a*x+c*y+u,b*x+d*y+v]
  fn();A=old
 }
 function poly(col,p,h=.029){
  let [a,b,c,d,u,v]=A
  let q=p.map(([x,y])=>[a*x+c*y+u,b*x+d*y+v])
  if(q.every(r=>r[0]<-4)||q.every(r=>r[0]>724)||q.every(r=>r[1]<-4)||q.every(r=>r[1]>1284))return
  function bound(x,max){
   if(x< -10)return -10-124*(1-Math.exp((x+10)/124))
   if(x>max+10)return max+10+124*(1-Math.exp(-(x-max-10)/124))
   return x
  }
  q=q.map(([x,y])=>[bound(x,720),bound(y,1280)])
  q=q.filter(([x,y],j)=>{let [X,Y]=q[(j+1)%q.length];return Math.hypot(x-X,y-Y)>.042})
  const cross=(a,b,c)=>(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
  for(let j=0;j<q.length;j++){
   for(let k=j+2;k<q.length;k++){
    let a=q[j],b=q[(j+1)%q.length],c=q[k],d=q[(k+1)%q.length]
    if(cross(a,b,c)*cross(a,b,d)<0&&cross(c,d,a)*cross(c,d,b)<0){
     q=k-j>q.length*.5?q.slice(j+1,k+1):[...q.slice(0,j+1),...q.slice(k+1)]
     j=-1;break
    }
   }
  }
  let area=q.reduce((a,[x,y],j)=>{let [X,Y]=q[(j+1)%q.length];return a+x*Y-y*X},0)
  if(q.length<3||Math.abs(area)<.25)return
  let z=depth;depth+=h+.72
  let rgb=[0,2,4].map(i=>n(parseInt(col.slice(i,i+2),16)/255))
  code.push('p'+code.length+'=extrude2d(['+q.map(r=>pt(...r)).join(',')+'],'+n(z)+','+n(z+h)+')|color('+rgb+')')
 }
 const P=(c,v,h)=>poly(c,typeof v==='string'?path(v):v,h)
 const oval=(c,x,y,w,h,r=0,steps=28)=>poly(c,Array.from({length:steps},(_,i)=>{
  let X=w*Math.cos(i*2*Math.PI/steps),Y=h*Math.sin(i*2*Math.PI/steps)
  return [x+X*Math.cos(r)-Y*Math.sin(r),y+Y*Math.cos(r)+X*Math.sin(r)]}))
 const L=(c,x,y,X,Y,w=2,w2=w)=>{let m=Math.hypot(X-x,Y-y);if(!m)return
  let a=(Y-y)/m/2,b=(x-X)/m/2
  poly(c,[[x-a*w,y-b*w],[X-a*w2,Y-b*w2],[X+a*w2,Y+b*w2],[x+a*w,y+b*w]])}
 const rect=(c,x,y,w,h)=>poly(c,[[x,y],[x+w,y],[x+w,y+h],[x,y+h]])
 function render(name,save=false){
  let session=engine.createSession()
  try{
   if(save)fs.writeFileSync(name+'.sculta',code.join('\n'))
   let out=session.eval(code.join('\n'),{strict:true})
   if(!out.ok)throw Error(JSON.stringify(out).slice(0,350))
   fs.writeFileSync(name+'.png',session.exportViewPngBytes({view:'top',size:2048,scene:true}))
  }catch(err){fs.writeFileSync('build/erro.sculta',code.join('\n'));throw err}
  finally{session.free()}
 }
 return {P,L,oval,group,rect,render}
}
