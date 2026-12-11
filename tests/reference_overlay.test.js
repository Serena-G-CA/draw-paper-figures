"use strict";
// Load the actual Studio script in a minimal DOM harness; test reference math and isolation.
// This does not replace a real-browser pointer/overlay visual regression test.
const assert=require("node:assert/strict");
const vm=require("node:vm");
const fs=require("node:fs");
const path=require("node:path");
const elements=new Map();
const doc={
 querySelector:()=>({content:"test-token"}),
 getElementById:id=>{
  if(!elements.has(id))elements.set(id,{
   addEventListener(){},style:{},value:"",checked:false,
   querySelector(){return null;},textContent:""
  });
  return elements.get(id);
 },
 addEventListener(){}
};
const revoked=[];
const context=vm.createContext({document:doc,window:{addEventListener(){}},URL:{revokeObjectURL:url=>revoked.push(url)},console});
vm.runInContext(fs.readFileSync(path.join(__dirname,"../paperfig/studio.js"),"utf8"),context);
const run=source=>vm.runInContext(source,context);
assert.equal(run("referenceFit(360,180,720,360).scale"),.5);
assert.equal(run("referenceFit(360,180,720,360).mismatch"),false);
assert.equal(run("referenceFit(360,180,720,720).scale"),.25);
assert.equal(run("referenceFit(360,180,720,720).mismatch"),true);
assert.throws(()=>run("referenceFit(0,180,720,360)"),/Invalid reference dimensions/);
run('project={layout:{width:360,height:180},spec:{title:"Original"}};reference={url:"blob:test",width:720,height:360}');
const before=run("JSON.stringify(project)");
run("clearReference()");
assert.equal(run("reference"),null);
assert.equal(run("JSON.stringify(project)"),before);
assert.deepEqual(revoked,["blob:test"]);
console.log("Reference fit and project isolation checks passed.");
