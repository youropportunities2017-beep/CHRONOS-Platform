const assert=require('node:assert/strict'),vm=require('node:vm'),fs=require('node:fs');
const calls=[];const c={era:0,box:(...a)=>calls.push(a),obj:(...a)=>calls.push(a.slice(1)),cyl:'cyl',sphere:'sphere',ring:'ring',vring:'vring',crystal:'crystal',Math};vm.createContext(c);vm.runInContext(fs.readFileSync('js/landmarks.js','utf8'),c);
for(let era=0;era<3;era++){c.era=era;for(const id of ['academy','youth','events','media','culture','international','projects']){calls.length=0;c.districtLandmark(id,55,48);assert.ok(calls.length>0);assert.ok(calls.every(a=>a.slice(0,6).every(Number.isFinite)));assert.ok(calls.every(a=>Math.abs(a[0]-55)<=8&&Math.abs(a[2]-48)<=8));}}
console.log('21 landmark combinations checked');
