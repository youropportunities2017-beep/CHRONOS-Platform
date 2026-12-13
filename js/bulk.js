/* Pure bulk-label operations, shared with automated tests. */
(function(root){'use strict';
function change(rows,ids,mode,label,replacement=''){
 if(!['add','remove','replace'].includes(mode)||!label.trim()||(mode==='replace'&&!replacement.trim()))throw Error('Invalid operation');
 const selected=new Set(ids);return rows.map(r=>{if(!selected.has(r.id))return r;let t=Array.isArray(r.tags)?r.tags:String(r.tags||'').split(',').map(x=>x.trim()).filter(Boolean);if(mode==='add')t=[...t,label];if(mode==='remove')t=t.filter(x=>x!==label);if(mode==='replace')t=t.map(x=>x===label?replacement:x);return {...r,tags:[...new Set(t)]}});
}
root.CHRONOSBulk={change};if(typeof module!=='undefined')module.exports={change};
})(globalThis);
