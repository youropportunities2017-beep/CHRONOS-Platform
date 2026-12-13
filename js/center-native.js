// Native CHRONOS center: same movement, camera and collision engine as the city.
(()=>{'use strict';
let floor=0,room=null,cabin=false,ride=null,doors=[],spots=[],lastDoor=null,indicator=null;
const floors=()=>window.CHRONOSCenter.floors;
const B=(x,y,z,w,h,d,c,solid=false,g=0)=>box(x,y,z,w,h,d,c,g,0,solid);
const wall='#dce5e9',base='#9db3bd',trim='#375568',wood='#ad8764';
function hot(name,x,z,fn){spots.push({name,x,z,fn})}
function desk(x,z){B(x,.95,z,2.5,.15,1.3,wood,true);for(const a of [-1,1])B(x+a, .45,z,.12,.9,1.1,trim);B(x,1.55,z-.3,1,.75,.12,trim);B(x,1.55,z-.21,.9,.62,.05,'#8ccfe4',false,.3)}
function seat(x,z){B(x,.5,z,1,.3,1,base,true);B(x,1,z,-0+1,.9,.18,trim)}
function plant(x,z){B(x,.35,z,.65,.7,.65,trim,true);obj(sphere,x,1.2,z,.65,.9,.65,'#43856c')}
function gate(x,z,a,name,fn){const side=a!==0;B(x,1.8,z,side?.18:3.3,3.6,side?3.3:.18,trim);B(x,1.7,z,side?.24:2.8,3.2,side?2.8:.24,floors()[floor].c,false,.12);hot(name,x+(side?-Math.sign(x)*1.8:0),z+(side?0:Math.sign(-z)*1.7),fn)}
function shell(){B(0,-.2,0,32,.4,36,base);B(0,6,0,32,.3,36,wall);for(const s of [-1,1]){B(s*15.8,3,0,.4,6,36,wall,true);B(0,3,s*17.8,32,6,.4,wall,true);for(let i=-2;i<=2;i++)B(i*5,5.8,0,1.6,.08,30,'#f4f7f8',false,.5)}}
function hallway(){shell();const f=floors()[floor];B(0,.03,0,7,.06,34,f.c,false,.08);for(const [i,r] of f.r.entries()){const side=i%2?-1:1,zz=11-Math.floor(i/2)*7.5;gate(side*9,zz,side,r[2]+' '+r[1],()=>openRoom(r));B(side*11,3,zz, .3,5,6,wall);plant(side*6,zz-2.8)}
gate(0,-16,0,'Վերելակ',enterCabin);
if(floor===0){gate(-5,16,0,'Դուրս գալ քաղաք',()=>window.CHRONOSCenterUI.city());gate(5,16,0,'Ժամանակի դարպաս',()=>window.CHRONOSCenterUI.core());obj(vring,5,2,15.7,1.9,1.9,1,'#b39ae7',.8)}
else gate(0,16,0,'Վերելակ · հարկերի ընտրություն',enterCabin);
}
function roomScene(){shell();const type=room[3],c=floors()[floor].c;gate(0,16,0,'Վերադառնալ միջանցք',()=>{room=null;rebuild(lastDoor||{x:0,z:12,yaw:0});});B(0,3,-17.5,12,3,.15,trim);B(0,3,-17.3,11,2.6,.1,c,false,.25);hot('Բացել ծառայությունը',0,-12,service);
if(['cinema','conference','class','game'].includes(type)){B(0,.4,-12,20,.8,5,c,true);for(let j=0;j<4;j++)for(let k=-2;k<=2;k++)seat(k*2.4,7-j*3)}
else if(['library','gallery','booth'].includes(type)){for(const s of [-1,1])for(let j=0;j<4;j++){B(s*11,2,-10+j*6,2,4,4,wood,true);for(let k=0;k<4;k++)B(s*9.9,.7+k*.85,-10+j*6,.15,.13,4,c)}desk(0,-9)}
else{for(const s of [-1,1])for(let j=0;j<3;j++){desk(s*6,7-j*6);seat(s*6,9-j*6)}desk(0,-9)}
for(const s of [-1,1]){plant(s*13,13);plant(s*13,-13)}}
function cabinScene(){B(0,-.2,0,7,.4,7,base);B(0,4,0,7,.3,7,wall);B(-3.4,2,0,.3,4,7,wall,true);B(3.4,2,0,.3,4,7,wall,true);B(0,2,-3.4,7,4,.3,wall,true);B(0,2,3.4,7,4,.3,trim,true);for(const s of [-1,1]){B(s*.85,1.8,3.2,1.7,3.5,.14,'#b5c5cd');doors.push(objects[objects.length-1])}B(0,2.5,-3.15,2,.9,.14,trim);B(0,2.5,-3.05,1.7,.65,.08,'#6ed4bb',false,.5);B(-2.9,2,0,.08,3.2,1.3,'#263d50');for(let i=0;i<6;i++)B(-2.84,.7+i*.52,0,.08,.07,1.15,'#9db3bd');B(-2.79,.7+floor*.52,0,.1,.2,.9,'#70e6cb',false,.8);indicator=objects[objects.length-1];hot('Ընտրել հարկը',0,-1.5,panel);hot('Դուրս գալ վերելակից',0,1.7,leaveCabin)}
function draw(){spots=[];doors=[];if(cabin)cabinScene();else if(room)roomScene();else hallway()}
function title(){ $('place').textContent='YO · '+(floor+1)+' հարկ · '+(cabin?'Վերելակ':room?room[1]:floors()[floor].t)}
function rebuild(p={x:0,z:12,yaw:0}){scene='center';x=p.x;z=p.z;yaw=p.yaw||0;pitch=0;keys={};touchMove={x:0,y:0};build();title();interaction()}
function enter(){floor=0;room=null;cabin=false;ride=null;lastDoor=null;started=true;rebuild()}
function openRoom(r){lastDoor={x,z,yaw};room=r;rebuild()}
function enterCabin(){cabin=true;room=null;rebuild({x:0,z:1,yaw:0});panel()}
function leaveCabin(){if(ride)return;cabin=false;rebuild({x:0,z:-12,yaw:Math.PI})}
function panel(){if(ride)return;const p=$('platformPanel');p.replaceChildren();p.style.display='block';const h=document.createElement('h2');h.textContent='Վերելակ · '+(floor+1)+' հարկ';p.append(h);for(let i=0;i<6;i++){const b=document.createElement('button');b.textContent=(i+1)+' · '+floors()[i].t;b.disabled=i===floor;b.onclick=()=>{p.style.display='none';travel(i)};p.append(b)}const b=document.createElement('button');b.textContent='Դուրս գալ';b.onclick=()=>{p.style.display='none';leaveCabin()};p.append(b)}
function travel(i){if(ride||i===floor)return;ride={from:floor,to:i,start:performance.now(),duration:$('reduced').checked||matchMedia('(prefers-reduced-motion: reduce)').matches?100:900+Math.abs(i-floor)*650};keys={};touchMove={x:0,y:0};notify('Վերելակ · '+(floor+1)+' → '+(i+1))}
function update(now){if(!ride)return;const t=Math.min(1,(now-ride.start)/ride.duration);if(indicator)indicator.p[1]=.7+(ride.from+(ride.to-ride.from)*t)*.52;$('place').textContent='Վերելակ · '+(Math.round(ride.from+(ride.to-ride.from)*t)+1)+' հարկ';if(t>=1){floor=ride.to;ride=null;title();notify('Ժամանել ես '+(floor+1)+'-րդ հարկ');interaction()}}
function action(){if(ride)return {t:'Վերելակը շարժվում է…'};const nearest=spots.map(s=>({...s,d:Math.hypot(x-s.x,z-s.z)})).sort((a,b)=>a.d-b.d)[0];return nearest&&nearest.d<3.2?{t:nearest.name,l:nearest.name,a:nearest.fn}:{t:'Քայլիր դեպի դուռը կամ օգտվիր ուղղորդումից։'}}
function quick(){if(ride)return;if(cabin){panel();return}if(room){service();return}enterCabin()}
function service(){if(!room)return;const id=window.CHRONOSCenter.targets[room[0]];if(id)window.CHRONOSHub.open(id);else window.CHRONOSHub.open('classic')}
function bounds(nx,nz){return Math.abs(nx)<(cabin?3:15.3)&&Math.abs(nz)<(cabin?3:17.2)}
window.CHRONOSNativeCenter={draw,enter,update,action,quick,bounds,busy:()=>!!ride};
})();