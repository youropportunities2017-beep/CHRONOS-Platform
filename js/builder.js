(function(g){'use strict';
const KEY='chronos.builder.v1';const protectedIds=['cms','classic'];
function menuOrder(defaults,saved=[]){const ids=Object.keys(defaults),seen=new Set(),out=[];for(const r of saved){if(!r||!ids.includes(r.id)||seen.has(r.id))continue;seen.add(r.id);out.push({id:r.id,name:String(r.name||defaults[r.id]).slice(0,80),active:protectedIds.includes(r.id)||r.active!==false})}for(const id of ids)if(!seen.has(id))out.push({id,name:defaults[id],active:true});return out}
function moveSlot(order,id,target){const next=[...order];const a=next.indexOf(id);if(a<0||!Number.isInteger(target)||target<0||target>=next.length)throw Error('Անվավեր դիրք');[next[a],next[target]]=[next[target],next[a]];return next}
function fillTemplate(fields,template,values){return Object.fromEntries(fields.filter(([k])=>Object.hasOwn(template,k)&&!String(values[k]||'').trim()).map(([k])=>[k,String(template[k]||'')]))}
const defaults=[{name:'YO · կրթաթոշակ',values:{tags:'կրթաթոշակ',description:'👥 Թիրախային խումբը\n\n📋 Համառոտ նկարագրություն\n\n💰 Ֆինանսավորում/փոխհատուցում\n\n🗓️ Անցկացման օրերը/ժամկետը\n\n📍 Տեղակայումը\n\n🌐 Մասնակցության աշխարհագրությունը'}},{name:'YO · երիտասարդական ծրագիր',values:{tags:'երիտասարդական',description:'👥 Թիրախային խումբը\n\n📋 Համառոտ նկարագրություն\n\n💰 Ֆինանսավորում/փոխհատուցում\n\n🗓️ Անցկացման օրերը/ժամկետը\n\n📍 Տեղակայումը'}}];
function read(){try{const x=JSON.parse(localStorage.getItem(KEY));if(x&&Array.isArray(x.menu)&&Array.isArray(x.templates))return x}catch{}return {menu:[],templates:structuredClone(defaults)}}
function write(s){localStorage.setItem(KEY,JSON.stringify(s))}
g.CHRONOSBuilder={menuOrder,moveSlot,fillTemplate,read,write};if(typeof module!=='undefined')module.exports=g.CHRONOSBuilder;
})(globalThis);
