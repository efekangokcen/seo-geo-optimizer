// @scene architecture
window.createScene=({model,group,box,cyl,mat,key,pi,renderer})=>{
 const bone=mat(0xe4daca),wall=mat(0xf4eedc),metal=mat(0x39362d,.46,.33),wood=mat(0xa75f35),cedar=mat(0xca9569);
 const water=mat(0x579293,.32,.13),glass=mat(0x425653,.52,.14),stone=mat(0xada18c),leaf=mat(0x676f47),pine=mat(0x344631);
 renderer.toneMappingExposure=.93;key.position.set(-5,8,3);
 const plot=group(model,0,-1.05,0), floor=group(plot,0,.16,0),upper=group(floor,.38,1.05,-.19),roof=group(upper);
 box(plot,stone,5.4,.2,3.88,0,-.1,0);box(plot,bone,5.38,.07,3.86,0,.03,0);
 box(plot,wood,4.27,.045,2.85,0,.09,-.15);
 for(let i=0;i<18;i++)box(plot,cedar,3.27,.016,.13,.38,.12,-1.28+i*.14);
 box(plot,water,3.38,.055,.91,.81,.09,1.34);
 for(let i=0;i<6;i++)box(plot,wall,.34,.04,.7,-.98+i*.34,.133,1.35+i*.014).rotation.y=.04;
 for(let s of [-1,1])box(floor,wall,.18,.98,2.39,s*1.94,.47,-.29);
 box(floor,glass,3.8,.88,2.04,0,.43,-.38);
 for(let i=0;i<=11;i++)box(floor,metal,.038,.9,.07,-1.85+i*.336,.44,.66);
 box(floor,wood,.94,.93,.21,-1.15,.46,.74);
 for(let i=0;i<12;i++)box(floor,cedar,.038,.93,.07,-1.57+i*.078,.46,.87);
 box(floor,wall,4.58,.14,2.78,-.08,.94,-.25);
 box(floor,metal,4.43,.044,2.64,-.08,.846,-.25);
 box(upper,glass,3.08,.8,2,0,.37,-.1);
 box(upper,wall,.18,.9,2.46,-1.55,.405,-.02);
 for(let i=0;i<24;i++)box(upper,i%2?wood:cedar,.048,.78,.14,-1.4+i*.064,.37,1.02).rotation.y=.29;
 for(let i=0;i<20;i++)box(upper,wood,.12,.78,.03,1.58,.37,-1+i*.105);
 for(let i=0;i<5;i++)box(upper,metal,.035,.81,.07,.16+i*.34,.37,.935);
 box(roof,wall,3.57,.135,2.58,0,.835,-.025);
 box(roof,metal,3.49,.044,2.51,0,.747,-.025);
 box(roof,bone,3.3,.02,2.34,0,.905,-.025);
 box(roof,stone,.39,.35,.38,-.94,.965,-.67);
 for(let i=0;i<4;i++)box(plot,bone,.94,.064,.23,-1.57,.1+i*.055,1.86-i*.19);
 for(const [x,z,h] of [[-2.43,1.22,1.31],[-2.47,.56,1.96],[2.44,-1.53,1.73],[2.45,-.88,1.14],[-2.3,-1.55,1.36]]){
   cyl(plot,wood,.037,.049,h*.51,x,h*.28,z);
   for(let j=0;j<4;j++)cyl(plot,j%2?leaf:pine,.005,.235-j*.032,h*.5,x,h*(.47+j*.13),z)
 }
 return ({phase})=>{
   const a=phase(0,.52),b=phase(.51,1);
   model.rotation.set(.39+.26*a-.34*b,-.59+.96*a-.85*b,0,'XYZ');
   upper.position.y=1.05+.84*b;roof.position.y=.71*b;model.position.y=-.67*b;
   return 3.65-.13*a+.27*b
 }
};
// @scene fragrance
window.createScene=({T,pi,tau,model,group,mesh,mat,cyl,texture,brand,key,rim,renderer})=>{
 const gold=mat(0xe8b973,.93,.2),onyx=mat(0x221614,.36,.24),glass=mat(0xb5511c,.36,.13),base=mat(0x722805,.36,.13);
 const cap=group(model,0,1.12),bottle=group(model);
 key.position.set(-4,4,4);rim.intensity=3.4;renderer.toneMappingExposure=1.23;
 const turn=(parent,m,profile)=>mesh(parent,m,new T.LatheGeometry(profile.map(([r,y])=>new T.Vector2(r,y)),144));
 turn(bottle,glass,[[0,-1.95],[1.07,-1.95],[1.16,-1.9],[1.19,-1.78],[1.19,.46],[1.18,.54],[1.12,.63],[1,.71],[.63,.81],[.47,.89],[.4,.98],[0,.98]]);
 const polished=mat(0xffc886,.12,.16,{transparent:true,opacity:.23,depthWrite:false});
 turn(bottle,polished,[[1.12,-2],[1.215,-1.91],[1.225,-1.84],[1.225,.48],[1.21,.56],[1.145,.66],[1.01,.74],[.63,.84],[.45,.94]]);
 cyl(bottle,base,1.185,1.16,.125,0,-1.905);cyl(bottle,gold,1.188,1.188,.022,0,-1.83);
 for(let i=0;i<96;i++){
  const angle=tau*i/96;
  cyl(bottle,i%2?polished:glass,.019,.019,2.27,1.19*Math.sin(angle),-.662,1.19*Math.cos(angle))
 }
 const label=texture(1024,800,(c,w,h)=>{
  c.fillStyle='#fbefda';c.fillRect(0,0,w,h);
  c.strokeStyle='#a47c43';c.lineWidth=4;c.strokeRect(28,28,w-56,h-56);
  c.textAlign='center';c.fillStyle='#352215';c.font='36px Georgia';c.fillText('P A R F U M     /     0 7',512,158);
  c.font='144px Georgia';c.fillText(brand,512,444,897);c.font='italic 45px Georgia';c.fillText(document.querySelector('h1').textContent,512,579,900);
  c.font='28px Georgia';c.fillText('E A U   D E   P A R F U M',512,710)
 });
 const paper=mat(0xffffff,0,.88,{map:label});
 mesh(bottle,paper,new T.CylinderGeometry(1.24,1.24,1.61,96,1,true,-.86,1.72),0,-.61,0);
 cyl(model,gold,.42,.44,.22,0,.99);cyl(model,onyx,.29,.29,.055,0,1.12);
 cyl(model,gold,.25,.25,.32,0,1.29);cyl(model,onyx,.055,.055,.046,0,1.315,.241).rotation.x=pi/2;
 cyl(cap,gold,.56,.56,.055,0,0);cyl(cap,onyx,.63,.59,.86,0,.454);
 for(let i=0;i<56;i++){
  const a=i*tau/56;cyl(cap,onyx,.035,.021,.81,.609*Math.sin(a),.45,.609*Math.cos(a))
 }
 cyl(cap,gold,.63,.645,.023,0,.884);cyl(cap,onyx,.593,.61,.054,0,.923);
 return ({phase})=>{
   const a=phase(0,.52),b=phase(.5,1);
   cap.position.y=1.12+1.05*a-.9*b;cap.rotation.y=pi*a;
   model.rotation.set(.135+.18*a-.24*b,-.17+.56*a-.65*b,-.13+.16*a+.04*b);
   model.position.y=-.53*a+.12*b;
   return 2.59+.48*a-1.07*b
 }
};
// @scene cloud
window.createScene=({T,pi,model,group,mesh,box,cyl,mat,ball})=>{
 const shell=mat(0x132643,.55,.21),rim=mat(0x566892,.82,.28),vent=mat(0x020619,.25,.6);
 const neon=new T.MeshBasicMaterial({color:0x55ffd6}),blue=new T.MeshBasicMaterial({color:0x769cff});
 const layers=[],dots=[];
 for(let j=0;j<3;j++){
  const p=group(model);layers.push(p);
  box(p,shell,3.06,.59,2.54);box(p,rim,3.08,.028,2.55,0,.29,0);
  box(p,vent,3.01,.045,2.49,0,-.311,0);
  box(p,neon,3.04,.023,2.52,0,-.32,0);
  box(p,vent,1.85,.32,.04,-.5,0,1.27);
  for(let i=0;i<24;i++)box(p,rim,.024,.29,.046,-1.377+i*.076,0,1.28);
  for(let i=0;i<4;i++)ball(p,i===j?neon:blue,.042,.74+i*.18,0,1.286);
  for(let i=0;i<4;i++)box(p,vent,.035,.158,.397,1.528,0,.86-i*.58);
  for(let i=0;i<10;i++){
    box(p,rim,.016,.013,2.46,-1.37+i*.305,.309,0);
    box(p,rim,3,.013,.016,0,.309,-1.1+i*.244)
  }
  box(p,vent,1.3,.068,1.3,0,.33,0);box(p,neon,1.09,.029,1.09,0,.38,0);
  box(p,shell,1.035,.03,1.035,0,.405,0);
  for(let i=0;i<3;i++)box(p,neon,.11,.035,.49,(-1+i)*.19,.43,0).rotation.y=-.31
 }
 for(let i=0;i<4;i++){
  const x=(i%2?1:-1)*1.22,z=(i<2?-1:1)*.99;
  cyl(model,rim,.014,.014,2.24,x,0,z);
  dots.push(ball(model,neon,.064,x,0,z))
 }
 return ({progress,phase})=>{
  const a=phase(0,.51),b=phase(.51,1);
  layers.forEach((g,i)=>{g.position.y=(i-1)*(1.12+.59*a-.95*b);g.position.x=(i-1)*.33*a*(1-b)});
  dots.forEach((g,i)=>{g.position.y=Math.sin(i*pi/2+progress*pi*3)*1.08});
  model.rotation.set(.45-.27*a+.51*b,-.64+1.2*a-.92*b,.02+.08*a-.1*b);
  return 2.88+.2*a-.58*b
 }
};
// @scene wind
window.createScene=({T,model,group,mesh,cyl,mat,ball,tau,pi})=>{
 const white=mat(0xf4fafb,.24,.36),metal=mat(0xa6b6c5,.5,.33),green=mat(0x768e54),moss=mat(0x9cad65),sea=mat(0x14718a,.21,.19),sand=mat(0xf0e1b8);
 const ground=group(model,0,-1.55,0),hubs=[];
 cyl(ground,sea,2.48,2.44,.22);cyl(ground,sand,2.3,2.32,.09,0,.13);
 cyl(ground,green,2.23,2.26,.075,0,.2);
 for(let i=0;i<30;i++){
  const a=tau*i/30,r=1.88+.11*Math.cos(i*9);
  const hill=ball(ground,i%3?moss:green,.35,r*Math.cos(a),.214,r*Math.sin(a));hill.scale.y=.4+.34*Math.sin(i*7)
 }
 const shape=new T.Shape();shape.moveTo(-.04,0);shape.lineTo(-.105,.34);shape.quadraticCurveTo(-.12,.56,.034,1.46);shape.lineTo(.064,1.46);shape.lineTo(.045,.28);shape.lineTo(.04,0);shape.closePath();
 const blade=new T.ExtrudeGeometry(shape,{depth:.028,bevelSize:.009,bevelThickness:.008,bevelSegments:3});
 for(const [x,z,s] of [[-1.42,-.54,.59],[1.25,-.88,.71],[.06,.64,1]]){
   const tower=group(ground,x,.22,z);tower.scale.setScalar(s);
   cyl(tower,white,.066,.153,2.66,0,1.33);cyl(tower,metal,.158,.18,.22,0,.11);
   cyl(tower,white,.135,.12,.55,0,2.65,-.077).rotation.x=pi/2;
   const hub=group(tower,0,2.65,.233);hubs.push(hub);
   ball(hub,metal,.15);ball(hub,white,.125,0,0,.076);
   for(let i=0;i<3;i++){
    const arm=group(hub);arm.rotation.z=tau*i/3;mesh(arm,white,blade).rotation.y=.2
   }
 }
 return ({progress,phase})=>{
   const a=phase(0,.48),b=phase(.5,1);
   hubs.forEach((g,i)=>g.rotation.z=.12+i*.42+progress*(5.2+i*.54));
   model.rotation.set(.23+.34*a-.49*b,-.32+.98*a-.42*b,0);
   model.position.y=-.42+.17*a-.46*b;
   return 3.08+.18*a-.76*b
 }
};
