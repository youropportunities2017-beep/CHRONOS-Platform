/* Rendering budget and era-specific streetscape. */
const CHRONOSVisual=(()=>{
 function resolution(w,h,dpr,quality){const scale=Math.min(dpr||1,w<650?1.25:1.6)*quality;const d=Math.min(scale,Math.sqrt(2300000/(w*h)));return [Math.max(1,Math.floor(w*d)),Math.max(1,Math.floor(h*d))]}
 function palette(era){return [{road:'#b79b72',trim:'#e0c28d',leaf:'#79874e'},{road:'#697c7e',trim:'#e1e8d9',leaf:'#377956'},{road:'#637f94',trim:'#7be4ff',leaf:'#409b78'}][era]}
 function visible(o,cx,cz,limit){const r=Math.hypot(...o.s);return Math.hypot(o.p[0]-cx,o.p[2]-cz)<=limit+r}
 return {resolution,palette,visible};
})();
if(typeof module!=='undefined')module.exports=CHRONOSVisual;
function eraStreetscape(){
 const p=CHRONOSVisual.palette(era);
 for(let i=0;i<8;i++){const a=i*Math.PI/4,dx=Math.sin(a),dz=Math.cos(a);
 for(let k=0;k<5;k++){const d=43+k*10;
 if(era===0){box(dx*d,.08,dz*d,7.8,.06,.35,p.trim,0,a);}
 else if(era===1){box(dx*d,.09,dz*d,.16,.05,4,p.trim,0,a);}
 else{for(const s of [-1,1])box(dx*d+dz*s*3.7,.09,dz*d-dx*s*3.7,.15,.05,7,p.trim,.65,a);}
 }
 }
 // Garden beds are outside the central pedestrian lanes.
 for(let i=0;i<8;i++){const a=(i+.5)*Math.PI/4,xx=Math.sin(a)*33,zz=Math.cos(a)*33;
 obj(cyl,xx,.27,zz,1.7,.32,1.7,era===0?'#bb9460':era===1?'#a1ada5':'#bfdde6');
 obj(cyl,xx,.45,zz,1.45,.12,1.45,'#594e39');
 for(let j=0;j<3;j++){const b=j*2.094;obj(sphere,xx+Math.cos(b)*.7,.75,zz+Math.sin(b)*.7,.55,.5,.55,p.leaf);}
 }
}
