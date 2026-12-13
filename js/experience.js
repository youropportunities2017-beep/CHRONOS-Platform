// Personal appearance stays on this device. Sound is explicitly opt-in.
(function(){
const ids=['avatarStyle','avatarSkin','avatarHair'];
for(const id of ids){const el=$(id);try{const v=localStorage.getItem('chronos.look.'+id);if(v&&(id==='avatarStyle'?['era','indigo','earth'].includes(v):/^#[0-9a-f]{6}$/i.test(v)))el.value=v;}catch{}el.addEventListener('change',()=>{try{localStorage.setItem('chronos.look.'+id,el.value)}catch{};for(const p of avatarParts)p.o.hidden=true;const old=new Set(avatarParts.map(p=>p.o));objects=objects.filter(o=>!old.has(o));buildAvatar();});}
const old=new Set(avatarParts.map(p=>p.o));objects=objects.filter(o=>!old.has(o));buildAvatar();
let ctx,noise,gain,pan,filter;
function stop(){if(gain&&ctx)gain.gain.setTargetAtTime(0,ctx.currentTime,.08);}
$('ambientAudio').addEventListener('change',async()=>{if(!$('ambientAudio').checked){stop();return;}try{if(!ctx){ctx=new (window.AudioContext||window.webkitAudioContext)();const b=ctx.createBuffer(1,ctx.sampleRate*3,ctx.sampleRate),d=b.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1;noise=ctx.createBufferSource();noise.buffer=b;noise.loop=true;filter=ctx.createBiquadFilter();filter.type='lowpass';gain=ctx.createGain();gain.gain.value=0;pan=ctx.createStereoPanner?ctx.createStereoPanner():null;noise.connect(filter).connect(gain);if(pan)gain.connect(pan).connect(ctx.destination);else gain.connect(ctx.destination);noise.start();}await ctx.resume();}catch{$('ambientAudio').checked=false;notify('Ձայնը հասանելի չէ');}});
setInterval(()=>{if(!ctx||!gain)return;if(document.hidden||!$('ambientAudio').checked||!started||!$('hub').hidden||scene!=='city'){stop();return;}const dist=Math.hypot(x,z);const rain=$('weather').value==='rain';const volume=CHRONOSOps.get().volume/100;gain.gain.setTargetAtTime(Math.min(.075,(rain?.06:.035/(1+dist/24))*volume),ctx.currentTime,.2);filter.frequency.setTargetAtTime(rain?1800:450,ctx.currentTime,.2);if(pan)pan.pan.setTargetAtTime(rain?0:Math.max(-1,Math.min(1,(-x*Math.cos(yaw)-z*Math.sin(yaw))/Math.max(1,dist))),ctx.currentTime,.2);},200);
document.addEventListener('visibilitychange',()=>{if(document.hidden)stop()});
})();
