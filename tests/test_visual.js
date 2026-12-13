const assert=require('node:assert/strict'),V=require('../js/visual');
assert.deepEqual(V.resolution(400,800,1,1),[400,800]);
const [w,h]=V.resolution(3840,2160,2,1.5);assert.ok(w*h<=2300000);
assert.notEqual(V.palette(0).road,V.palette(1).road);assert.notEqual(V.palette(1).trim,V.palette(2).trim);
assert.equal(V.visible({p:[300,0,0],s:[1,1,1]},0,0,115),false);
assert.equal(V.visible({p:[0,0,0],s:[260,1,260]},100,0,115),true);
console.log('6 visual checks passed');
