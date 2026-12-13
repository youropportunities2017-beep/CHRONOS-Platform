const assert=require('node:assert/strict');const B=require('../js/builder.js');
assert.deepEqual(B.moveSlot(['a','b','c'],'a',2),['c','b','a']);assert.throws(()=>B.moveSlot(['a'],'a',2));
assert.equal(B.menuOrder({cms:'CMS',a:'A'},[{id:'cms',active:false}])[0].active,true);
assert.deepEqual(B.menuOrder({a:'A',b:'B'},[{id:'b',name:'New'},{id:'b'}]).map(x=>x.id),['b','a']);
assert.deepEqual(B.fillTemplate([['title'],['tags']],{title:'T',tags:'X'},{title:'Existing'}),{tags:'X'});
console.log('5 builder checks passed');
