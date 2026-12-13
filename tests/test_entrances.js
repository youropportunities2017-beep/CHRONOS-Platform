const assert=require('node:assert/strict'), E=require('../js/entrances');
const d=[{id:'academy',active:true},{id:'garden',active:true},{id:'media',active:false},{id:'core',active:true}];
const doors=E.doors(d,()=>[20,30]);assert.deepEqual(doors,[{id:'academy',x:20,z:40}]);assert.equal(E.near(20,44,doors).id,'academy');assert.equal(E.near(20,46,doors),null);assert.equal(E.near(0,0,[{id:'a',x:4,z:0},{id:'b',x:2,z:0}]).id,'b');console.log('4 entrance checks passed');
