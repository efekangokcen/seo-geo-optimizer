// Sector-independent Three.js host. scene.js owns geometry, art direction and timing.
(()=>{
'use strict';
const host=document.querySelector('.visual'),canvas=host.querySelector('canvas');
const panels=[...document.querySelectorAll('.panel')],nav=[...document.querySelectorAll('[data-step]')];
const reduced=matchMedia('(prefers-reduced-motion: reduce)');
const clamp=x=>Math.max(0,Math.min(1,x)),ease=x=>(x=clamp(x),x*x*(3-2*x));
let raf=0,drag,spin=0,tilt=0,render=null,dirty=true,lost=false;
const schedule=()=>{if(!raf)raf=requestAnimationFrame(update)};
function update(){
 raf=0;
 const compact=innerWidth<=760,still=reduced.matches;
 const rects=panels.map(p=>p.getBoundingClientRect());
 let step=0;
 for(let i=1;i<rects.length;i++)step+=ease(1-rects[i].top/rects[i-1].height);
 const current=Math.round(step);
 const target=n=>panels[n].classList.contains('right')?29:71;
 const k=Math.floor(step),mix=step-k;
 const x=target(k)*(1-mix)+target(Math.min(k+1,panels.length-1))*mix;
 host.style.left=(compact?50:still?target(0):x)+'%';
 nav.forEach((el,i)=>el.classList.toggle('active',i===current));
 panels.forEach((el,i)=>{
   const distance=Math.abs(rects[i].top/rects[i].height);
   const visible=still?1:ease(1.75-distance*(compact?5:3.6));
   el.style.opacity=visible;
   el.classList.toggle('out',visible===0);
 });
 const bounds=host.getBoundingClientRect();
 if(!render||lost||bounds.bottom<=0||bounds.top>innerHeight)return;
 try{
   const progress=still?0:step/Math.max(1,panels.length-1);
   render({progress,step:still?0:step,spin,tilt,compact,still,size:host.clientWidth,dirty,
           phase:(start,end)=>ease((progress-start)/(end-start))});
   dirty=false;
   host.classList.add('ready');canvas.tabIndex=0;document.body.classList.remove('flat')
 }catch(error){console.error(error);fallback();render=null}
}
function fallback(){
 document.body.classList.add('flat');host.classList.remove('ready');
 if(canvas)canvas.tabIndex=-1
}
addEventListener('scroll',schedule,{passive:true});
addEventListener('resize',()=>{dirty=true;schedule()});
reduced.addEventListener('change',schedule);
update();
if(!canvas||!window.THREE||!window.createScene){fallback();return}
const T=THREE,pi=Math.PI,tau=pi*2,scene=new T.Scene();
const camera=new T.OrthographicCamera(-3,3,3,-3,.01,100);
camera.position.z=16;
let renderer;
try{renderer=new T.WebGLRenderer({canvas,alpha:true,antialias:true,powerPreference:'low-power'})}
catch(e){fallback();return}
renderer.outputColorSpace=T.SRGBColorSpace;
renderer.toneMapping=T.ACESFilmicToneMapping;
renderer.toneMappingExposure=1.1;
function place(parent,item,x=0,y=0,z=0){
 item.position.set(x,y,z);parent.add(item);return item
}
const group=(parent,...v)=>place(parent,new T.Group(),...v);
const mesh=(p,m,geom,...v)=>place(p,new T.Mesh(geom,m),...v);
const box=(p,m,w,h,d,...v)=>mesh(p,m,new T.BoxGeometry(w,h,d),...v);
const cyl=(p,m,r1,r2,h,...v)=>mesh(p,m,new T.CylinderGeometry(r1,r2,h,64),...v);
const ball=(p,m,r,...v)=>mesh(p,m,new T.SphereGeometry(r,28,20),...v);
const mat=(color,metalness=.05,roughness=.5,options={})=>new T.MeshStandardMaterial({color,metalness,roughness,...options});
function texture(w,h,paint){
 const c=document.createElement('canvas');c.width=w;c.height=h;paint(c.getContext('2d'),w,h);
 const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;return t
}
const env=texture(1024,512,c=>{
 c.fillStyle='#3d4149';c.fillRect(0,0,1024,512);
 for(const [x,y,w,h,col] of [[0,0,1024,120,'#ffffff'],[98,145,80,200,'#ffffff'],[215,122,192,130,'#f9ebd7'],[515,88,24,300,'#fff'],[740,98,125,195,'#e4f0ff'],[930,100,10,310,'#fff'],[0,410,1024,102,'#808083']]){
 c.fillStyle=col;c.fillRect(x,y,w,h)}
});
env.mapping=T.EquirectangularReflectionMapping;scene.environment=env;
const root=group(scene),model=group(root);
const key=place(scene,new T.DirectionalLight(0xfff3df,2.35),-4,7,5);
const rim=place(scene,new T.DirectionalLight(0xe2edff,2.3),4,4,-4);
const fill=place(scene,new T.HemisphereLight(0xffffff,0xc6b4a5,.64));
const brand=document.querySelector('.logo').textContent.trim();
let animate;
try{
 animate=window.createScene({T,pi,tau,model,scene,camera,renderer,key,rim,fill,group,mesh,box,cyl,ball,mat,texture,brand});
 if(typeof animate!=='function'||!model.children.length)throw Error('Scene requires geometry and a frame function')
}catch(error){console.error(error);fallback();return}
render=state=>{
 if(state.dirty){
   const size=Math.max(1,state.size);renderer.setPixelRatio(Math.min(devicePixelRatio,1.8,1750/size));
   renderer.setSize(size,size,false)
 }
 root.rotation.set(state.tilt,state.spin,0,'YXZ');
 const half=animate(state);
 if(!Number.isFinite(half)||half<=0)throw Error('Invalid scene extent');
 camera.left=camera.bottom=-half;camera.right=camera.top=half;camera.updateProjectionMatrix();
 renderer.render(scene,camera)
};
canvas.onpointerdown=e=>{drag=[e.clientX,e.clientY,spin,tilt];canvas.setPointerCapture(e.pointerId)};
canvas.onpointermove=e=>{
 if(!drag)return;
 spin=drag[2]+(e.clientX-drag[0])*.009;
 tilt=Math.max(-.55,Math.min(.55,drag[3]+(e.clientY-drag[1])*.005));schedule()
};
canvas.onlostpointercapture=()=>{drag=null};
canvas.ondblclick=()=>{spin=tilt=0;schedule()};
canvas.onkeydown=e=>{
 if(['ArrowLeft','ArrowRight','Home'].includes(e.key)){
 e.preventDefault();spin+=e.key==='ArrowLeft'?-.23:.23;if(e.key==='Home')spin=tilt=0;schedule()
 }
};
canvas.addEventListener('webglcontextlost',ev=>{ev.preventDefault();lost=true;fallback()});
canvas.addEventListener('webglcontextrestored',()=>{lost=false;dirty=true;schedule()});
update();
})();
