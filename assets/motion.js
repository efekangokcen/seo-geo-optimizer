// Original parametric headphone model. Units are relative to the ear cup.
(()=>{
const listen=document.querySelector('.listen');
if(listen){
 let ctx,timer;
 function stop(){
  clearTimeout(timer);if(ctx)ctx.close();ctx=null;
  listen.setAttribute('aria-pressed','false');listen.firstElementChild.textContent='▶';listen.lastElementChild.textContent='Ses demosu'
 }
 listen.onclick=()=>{
  if(ctx)return stop();
  ctx=new AudioContext();ctx.resume();
  for(let i=0;i<24;i++){
   let t=ctx.currentTime+i*.42,o=ctx.createOscillator(),g=ctx.createGain(),pan=ctx.createStereoPanner();
   o.frequency.value=220*Math.pow(2,[0,7,14,16,19,14,7,0,5,12,16,19][i%12]/12);
   pan.pan.value=Math.sin(i*.66)*.78;
   g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(.085,t+.05);g.gain.exponentialRampToValueAtTime(.0001,t+2.2);
   o.connect(g).connect(pan).connect(ctx.destination);o.start(t);o.stop(t+2.23)
  }
  listen.setAttribute('aria-pressed','true');listen.firstElementChild.textContent='Ⅱ';listen.lastElementChild.textContent='Durdur';timer=setTimeout(stop,12000)
 };
 document.addEventListener('visibilitychange',()=>{if(document.hidden)stop()})
}
const host=document.querySelector('.visual'), canvas=host.querySelector('canvas'), reduced=matchMedia('(prefers-reduced-motion: reduce)');
const clamp=x=>Math.max(0,Math.min(1,x)), smooth=x=>(x=clamp(x),x*x*(3-2*x));
const buttons=[...document.querySelectorAll('[data-finish]')], stories=[...document.querySelectorAll('.chapter')];
let explode=0, draw, color=0, spin=0, tilt=0, yaw=0, zoom=1, pan=0, tick=0, dirty=true;
function update(){
 tick=0;
 const w=innerWidth,h=innerHeight, mobile=w<=760;
 const [a,b]=stories.map(el=>smooth(1-el.getBoundingClientRect().top/h));
 let position=mobile?54-4*a:70-41*a+41*b;
 if(reduced.matches)position=mobile?52:70;
 const panels=[...document.querySelectorAll('.panel')];
 panels.forEach((section,i)=>{
  const dist=section.getBoundingClientRect().top/h;
  const opacity=reduced.matches?1:smooth(1.65-Math.abs(dist)*(mobile?4.7:3.55));
  section.style.opacity=opacity;
  section.classList.toggle('out',opacity===0);
 });
 explode=reduced.matches?0:smooth((b-.12)/.88);
 host.style.left=position+'%';
 host.style.top=mobile?(33-a)+'%':(49+(reduced.matches?0:2*a))+'%';
 host.style.setProperty('--light',a-b);
 yaw=reduced.matches?0:a*1.55-b*1.39;
 zoom=reduced.matches?1:1+a*.24-b*.16;
 pan=reduced.matches?0:a*.21+b*.20;
 document.querySelectorAll('[data-step]').forEach((el,i)=>el.classList.toggle('active',i===(b>.5?2:a>.5?1:0)));
 if(!canvas)host.style.transform='translate(-50%,-50%) scale('+zoom+') rotate('+yaw*6+'deg)';
 if(draw && host.getBoundingClientRect().bottom>0)draw();
}
const schedule=()=>{if(!tick)tick=requestAnimationFrame(update)};
addEventListener('scroll',schedule,{passive:true});
addEventListener('resize',()=>{dirty=true;schedule()});
reduced.addEventListener('change',schedule);
function select(i){
 color=i;
 buttons.forEach((x,j)=>x.setAttribute('aria-pressed',String(i===j)));
 if(buttons[i])document.querySelector('#finish').textContent=buttons[i].title;
 schedule();
}
buttons.forEach((el,i)=>el.onclick=()=>select(i));
select(0); update();
function fallback(){
 document.body.classList.add('flat');
 if(canvas)canvas.tabIndex=-1
}
if(!canvas||!window.THREE){fallback();return}
const T=THREE,PI=Math.PI,TAU=PI*2,scene=new T.Scene(),camera=new T.OrthographicCamera(-3,3,3,-3,.01,100);
let renderer;
try{renderer=new T.WebGLRenderer({canvas,alpha:true,antialias:true,powerPreference:'low-power'})}catch(e){fallback();return}
camera.position.z=15;
renderer.outputColorSpace=T.SRGBColorSpace;
renderer.toneMapping=T.ACESFilmicToneMapping;
renderer.toneMappingExposure=1.02;
const group=p=>{const g=new T.Group();p.add(g);return g},model=group(scene);
function map(w,h,paint){
 const c=document.createElement('canvas');c.width=w;c.height=h;
 paint(c.getContext('2d'),w,h);return new T.CanvasTexture(c)
}
// Photographic studio softboxes reflected in metal
const env=map(1024,512,(c,w,h)=>{
 c.fillStyle='#191b20';c.fillRect(0,0,w,h);
 for(let [x,y,u,v,col] of [[0,40,1024,84,'#fff'],[0,194,175,100,'#fbfcff'],[260,70,160,141,'#ffffff'],[470,120,20,260,'#fff'],[525,135,130,108,'#f9fafa'],[800,185,36,196,'#fff'],[850,90,120,167,'#eeefff'],[0,406,1024,106,'#757575']]){
 c.fillStyle=col;c.fillRect(x,y,u,v)}
});
env.mapping=T.EquirectangularReflectionMapping;env.colorSpace=T.SRGBColorSpace;
scene.environment=env;
function light(x,y,z,intensity,tone=0xffffff){let l=new T.DirectionalLight(tone,intensity);l.position.set(x,y,z);scene.add(l)}
light(-4,7,3,2.4); light(2,4,-4,3.4,0xe5eeff);light(5,-1,3,1.4);light(-4,0,-2,1.7);
let seed=71;
const rnd=()=>((seed=seed*16807%2147483647)/2147483647);
const grain=map(512,512,(ctx,w,h)=>{
 const d=ctx.createImageData(w,h);
 for(let i=0;i<d.data.length;i+=4){const n=30+rnd()*210;d.data.set([n,n,n,255],i)}ctx.putImageData(d,0,0)
});
grain.wrapS=grain.wrapT=T.RepeatWrapping;grain.repeat.set(4,1.4);
const fabric=map(256,256,(c,w,h)=>{
 c.fillStyle='#999';c.fillRect(0,0,w,h);
 for(let i=0;i<64;i++)for(let j=0;j<64;j++){
 c.fillStyle=(i+j)%2?'#000':'#555';c.fillRect(4*i,4*j,3,3)
 }
});fabric.wrapS=fabric.wrapT=T.RepeatWrapping;fabric.repeat.set(5,1);
function mat(color,metalness,roughness,bumpMap,bumpScale=.005){
 return new T.MeshStandardMaterial({color,metalness,roughness,...(bumpMap?{bumpMap,bumpScale}:{})})
}
const shell=mat(0x414449,.76,.32,grain,.0012), face=mat(0x34363a,.55,.42,grain,.001),leather=mat(0x232429,.04,.59,grain,.014),pad=mat(0x222327,.06,.6,grain,.018),mesh=mat(0x101115,.05,.83,fabric,.024),trim=mat(0x939598,.97,.23),inner=mat(0x101015,.27,.42),ink=mat(0x060608,.14,.7),accent=mat(0xff4b0b,.28,.29),mark=mat(0xb3b4b7,.66,.33);
function part(p,geo,m,x=0,y=0,z=0){const a=new T.Mesh(geo,m);a.position.set(x,y,z);p.add(a);return a}
function ring(p,profile,m,ratio=.865,n=128){
 let geo=new T.LatheGeometry(profile.map(([y,r])=>new T.Vector2(r,y)),n);
 let o=part(p,geo,m);o.scale.z=ratio;return o
}
function bead(p,y,r,t,m,ratio=.865){let o=part(p,new T.TorusGeometry(r,t,10,128),m,0,y);o.rotation.x=PI/2;o.scale.y=ratio;return o}
function pill(p,m,r,length,x,y,z){let obj=part(p,new T.CapsuleGeometry(r,length,6,12),m,x,y,z);return obj}
function circle(p,m,r,t,x,y,z){return part(p,new T.CylinderGeometry(r,r,t,40),m,x,y,z)}
const cos=Math.cos,sin=Math.sin;
function sheet(p,m,rows,cols,curve){
 let pos=[],idx=[],uv=[];
 for(let i=0;i<=rows;i++)for(let j=0;j<=cols;j++){
 let a=i*(cols+1)+j,b=a+cols+1;
 pos.push(...curve(i/rows,j/cols));uv.push(i/rows,j/cols);
 if(i<rows&&j<cols)idx.push(a,b,a+1,a+1,b,b+1);
 }
 let g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));
 g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(idx);g.computeVertexNormals();m.side=T.DoubleSide;return part(p,g,m)
}
const sp=(x,n)=>Math.sign(x)*Math.pow(Math.abs(x),n);
function band(start,end,r,width,depth,m,shift=0){
 return sheet(model,m,120,36,(u,v)=>{
 const t=start+(end-start)*u,a=v*TAU,k=r+depth*sp(cos(a),.68),z=width*sp(sin(a),.68);
 return [k*sin(t),.12+k*cos(t)*1.11+shift,z]
 })
}
band(-1.31,1.31,1.72,.369,.125,leather);
band(-1.295,1.295,1.65,.325,.145,pad);
band(-1.29,1.29,1.708,.372,.012,inner);
let cover,diaphragm,coil;
for(let s of [-1,1]){
 let crown=group(model);crown.scale.x=s;
 band(s*1.26,s*1.36,1.72,.373,.128,shell);
 band(s*1.352,s*1.37,1.72,.37,.128,trim);
 band(s*1.37,s*1.384,1.72,.33,.10,inner);
 band(s*1.378,s*1.56,1.72,.214,.079,trim);
 let hinge=pill(crown,shell,.132,.34,1.723,.065,0);hinge.scale.z=1.62;
 let joint=group(crown);joint.position.set(1.71,-.09,0);joint.rotation.z=-PI/2;
 circle(joint,inner,.202,.25,0,0,0);circle(joint,trim,.159,.05,0,.124,0);
 let ear=group(crown);ear.position.set(1.475,-.95,0);ear.rotation.z=-PI/2-.205;
 ring(ear,[[-.245,0],[-.245,.97],[-.23,1.063],[-.194,1.105],[-.15,1.12],[-.106,1.119]],inner);
 ring(ear,[[-.12,1.114],[-.103,1.139],[-.068,1.15],[.07,1.149],[.128,1.144],[.203,1.12],[.26,1.083],[.326,1.023],[.36,.966],[.39,.88],[.4,.823],[.403,0]],shell);
 bead(ear,-.092,1.137,.009,trim);bead(ear,.102,1.146,.008,inner);
 bead(ear,.38,.912,.014,trim);bead(ear,.399,.844,.018,inner);
 const lid=group(ear);
 if(s===1){
  cover=lid;diaphragm=group(ear);coil=group(ear);
  const copper=mat(0xcf642c,.79,.3);
  circle(ear,inner,.688,.032,0,.415,0);
  circle(diaphragm,trim,.663,.052,0,.425,0);
  circle(diaphragm,ink,.630,.06,0,.426,0);
  for(let i=0;i<16;i++)bead(diaphragm,.458,.24+i*.024,.009,i%4===0?shell:face,1);
  circle(diaphragm,accent,.23,.08,0,.438,0);
  circle(diaphragm,ink,.175,.09,0,.44,0);
  circle(coil,shell,.516,.072,0,.43,0);
  circle(coil,inner,.43,.078,0,.43,0);
  for(let i=0;i<12;i++)bead(coil,.473,.27+i*.016,.008,copper,1);
  for(let i=0;i<16;i++)circle(coil,ink,.02,.085,.477*cos(i*PI/8),.43,.477*sin(i*PI/8))
 }
 ring(lid,[[.403,.0001],[.403,.82],[.411,.83],[.428,.823],[.443,.796],[.455,.724],[.464,.58],[.474,.36],[.478,.0001]],face);
 bead(lid,.429,.814,.006,shell);
 // Padded ring with small radial folds along its inner seam
 sheet(ear,pad,256,56,(u,v)=>{
 let t=u*TAU,a=v*TAU,w=(.5+.5*cos(a))*.52+.35,wrinkle=(sin(71*t+3*sin(8*t)+2*sin(a))+sin(121*t+sin(16*t))*.37)*(.002+.012*(1-w));
 let r=.852+(.289+wrinkle)*sp(cos(a),.78);
 return [r*sin(t),-.488+(.308+wrinkle)*sp(sin(a),.81),(.824*r-.026)*cos(t)]
 });
 bead(ear,-.624,1.112,.007,leather,.799);
 ring(ear,[[-.23,0],[-.272,.65],[-.311,.71]],mesh,.78);
 for(let k=-2;k<=2;k++){
 const bar=pill(lid,mark,.021,[.086,.204,.328,.204,.086][k+2],0,.479,k*.076);
 bar.rotation.z=PI/2;bar.rotation.y=.14
 }
 let pivot=group(ear);pivot.position.set(-.948,.060,0);pivot.rotation.z=PI/2;
 circle(pivot,shell,.142,.213,0,.035,0);circle(pivot,inner,.128,.008,0,.154,0);
 for(let i=0;i<19;i++){
 const t=1.3+i*.027;const port=circle(ear,ink,.008,.009,1.15*sin(t),.006,.994*cos(t));port.rotation.z=-PI/2
 }
 let dial=group(ear);dial.position.set(.7,.004,.78);dial.rotation.x=PI*.28;dial.rotation.z=-.69;
 circle(dial,inner,.144,.04,0,0,0);circle(dial,accent,.137,.074,0,.043,0);
 for(let i=0;i<48;i++)circle(dial,accent,.006,.059,.137*cos(i*TAU/48),.043,.137*sin(i*TAU/48));
 circle(dial,shell,.115,.017,0,.083,0);
 let slot=pill(ear,inner,.034,.22,.24,.02,.972);slot.rotation.z=PI/2;slot.rotation.y=-.18;
 let tab=pill(ear,accent,.024,.125,.234,.045,.982);tab.rotation.z=PI/2;tab.rotation.y=-.18;
}
const colors=[
 [0x45474b,0x303236,0x252629,0x242528,0xacadb0,0xd2d4d5],
 [0xc7beb0,0xd9d2c8,0xc5bbae,0xb9ad9f,0xe1dace,0x615d58],
 [0x52657c,0x3f5269,0x273343,0x303e4e,0xbfcada,0xbac3cb]
];
let last=-1;
draw=()=>{
 if(dirty){
 const w=host.clientWidth,h=host.clientHeight;
 renderer.setPixelRatio(Math.min(devicePixelRatio,1.75,1900/w));renderer.setSize(w,h,false);
 dirty=false
 }
 if(last!==color){
 [shell,face,leather,pad,trim,mark].forEach((m,i)=>m.color.setHex(colors[color][i]));last=color;
 }
 cover.position.y=explode*1.43;
 diaphragm.position.y=explode*.33;
 coil.position.y=explode*.84;
 diaphragm.visible=coil.visible=explode>.025;
 model.rotation.set(.13+tilt,-.88+yaw+spin,-.31+.09*yaw+explode*.22,'ZXY');
 model.position.set(-explode*.58,.15+pan,0);
 const dim=(innerWidth<=760&&explode>.1?2.76+.19*explode:2.76)/zoom;
 host.classList.toggle('expanded',explode>.25);
 camera.left=camera.bottom=-dim;camera.right=camera.top=dim;camera.updateProjectionMatrix();
 renderer.render(scene,camera);host.classList.add('ready');document.body.classList.remove('flat');canvas.tabIndex=0
};
let drag;
canvas.onpointerdown=e=>{drag=[e.clientX,e.clientY,spin,tilt];canvas.setPointerCapture(e.pointerId)};
canvas.onpointermove=e=>{if(drag){
 spin=drag[2]+(e.clientX-drag[0])*.009;
 tilt=Math.max(-.62,Math.min(.62,drag[3]+(e.clientY-drag[1])*.004));schedule()
}};
canvas.onlostpointercapture=()=>{drag=null};
canvas.onkeydown=e=>{if(['ArrowLeft','ArrowRight','Home'].includes(e.key)){e.preventDefault();spin+=e.key==='ArrowLeft'?-.25:.25;if(e.key==='Home')spin=tilt=0;schedule()}};
canvas.ondblclick=()=>{spin=tilt=0;schedule()};
canvas.addEventListener('webglcontextlost',()=>{host.classList.remove('ready');fallback()});
canvas.addEventListener('webglcontextrestored',()=>{dirty=true;schedule()});
update();
})();
