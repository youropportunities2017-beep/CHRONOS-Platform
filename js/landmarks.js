// District-specific roof ornaments, within the existing building footprint.
function districtLandmark(id,x,z){
 const trim=['#c49a60','#627e8b','#6de4ed'][era], pale=['#dfc294','#dce8e9','#d8f2f5'][era], glow=era===2?.65:0;
 const h=id==='academy'?12:9, top=era===0?h*.98+2.8:era===1?h+.55:h*1.17;
 switch(id){
 case 'academy': for(let k=-2;k<=2;k++)box(x+k*1.1,top+1,z, .85,1.8,2,pale,glow);break;
 case 'youth': for(let k=-1;k<=1;k++){obj(cyl,x+k*3,top+1,z,.7,2,.7,trim);obj(sphere,x+k*3,top+2.3,z,.8,.8,.8,pale,glow)}break;
 case 'events': for(let k=0;k<7;k++){let a=Math.PI*k/6;box(x+Math.cos(a)*5,top+.7,z+Math.sin(a)*4,1.1,1.4,1.1,pale,glow,a)}break;
 case 'media':obj(cyl,x,top+2,z,.18,4,.18,trim);for(let k=0;k<3;k++)obj(ring,x,top+2+k*.65,z,1.7-k*.4,1,1.7-k*.4,pale,glow);break;
 case 'culture':obj(vring,x,top+2,z,2.2,2.2,2.2,trim,glow);obj(crystal,x,top+2,z,.8,1.5,.8,pale,glow);break;
 case 'international':obj(sphere,x,top+2,z,1.8,1.8,1.8,trim,glow);obj(vring,x,top+2,z,2,2,2,pale,glow);obj(ring,x,top+2,z,2,1,2,pale,glow);break;
 case 'projects':for(let k=-1;k<=1;k++){box(x+k*3,top+.6,z,2,1.2,2,pale,glow);obj(crystal,x+k*3,top+1.8,z,.6,1.1,.6,trim,glow)}break;
 }
}
