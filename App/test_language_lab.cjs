const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const path=require('node:path');
const {Worker}=require('node:worker_threads');
const root=path.join(__dirname,'web/studio');
function lab(){
 const context={window:{addEventListener(){}},fetch,AbortSignal,AbortController,setTimeout,clearTimeout,performance,navigator:{onLine:true},URL};
 vm.createContext(context);vm.runInContext(fs.readFileSync(path.join(root,'assets/language-support.js'),'utf8')+'\nglobalThis.lab=LanguageLab;',context);return {context,lab:context.lab};
}
function run(data,timeout=3000){return new Promise((resolve,reject)=>{
 const worker=new Worker(`const {parentPort}=require('node:worker_threads');global.self=globalThis;global.postMessage=d=>parentPort.postMessage(d);parentPort.on('message',d=>self.onmessage({data:d}));require(${JSON.stringify(path.join(root,'assets/lab-worker.js'))});`,{eval:true});
 const timer=setTimeout(()=>{worker.terminate();reject(Error('timeout'));},timeout);
 worker.on('message',m=>{if(m.type==='done'){clearTimeout(timer);worker.terminate();resolve(m);}});worker.on('error',reject);worker.postMessage(data);
});}
test('workspace search returns file paths and source locations without changing drafts',()=>{
 const context={window:{addEventListener(){}}};
 const source=fs.readFileSync(path.join(__dirname,'web/editor-workspace.js'),'utf8');
 vm.runInNewContext(source+';globalThis.search=findWorkspaceEntries;',context);
 const files=[{path:'src/main.py',code:'# title\r\n  print("value")'},{path:'tests/test_main.py',code:'assert True'}];
 assert.deepEqual(Array.from(context.search(files,'src main','files'),row=>row.file.path),['src/main.py']);
 assert.deepEqual(Array.from(context.search(files,'PRINT','text'),row=>[row.file.path,row.line,row.column]),[['src/main.py',2,3]]);
 assert.equal(context.search(files,'','text').length,0);
 assert.equal(files[0].code,'# title\r\n  print("value")');
});
test('source file extensions select the correct execution engine',()=>{
 const {lab:l}=lab();for(const [p,lang] of Object.entries({'app.js':'javascript','app.ts':'typescript','query.sql':'sql','main.py':'python','main.cpp':'cpp','Main.java':'java','index.html':'html','style.css':'html','app.cs':'csharp','query.mongo':'mongodb'}))assert.equal(l.detect(p),lang,p);
});
test('opening HTML selects web mode and preserves the imported file text',()=>{
 const {context,lab:l}=lab();const select={value:'typescript'};let text;context.document={getElementById:()=>select};context.Playground={changeLang(){},webTab(){},instance:{setValue:v=>text=v},save(){},renderPreview(){}};l.capture=()=>{};l.persist=()=>{};l.render=()=>{};l.files=[{path:'index.html',code:'<h1>Keep this file</h1>'}];l.open('index.html');assert.equal(select.value,'html');assert.equal(text,'<h1>Keep this file</h1>');
});
test('JavaScript prints values, objects, undefined and asynchronous output',async()=>{
 const r=await run({language:'javascript',code:'console.log(undefined, 12n); const o={};o.self=o;console.log(o);setTimeout(()=>console.log("later"),20);await Promise.resolve();console.log("now");',stdin:'',filename:'main.js'});
 assert.equal(r.exitCode,0);assert.match(r.stdout,/undefined 12n/);assert.match(r.stdout,/Circular/);assert.ok(r.stdout.indexOf('later')>r.stdout.indexOf('now'));
});
test('JavaScript stdin and relative workspace modules execute',async()=>{
 const r=await run({language:'javascript',code:'const add=require("./math");const raw=require("fs").readFileSync(0,"utf8");console.log(add(Number(raw),2));',stdin:'40',filename:'src/main.js',files:[{path:'src/math.js',code:'module.exports=(a,b)=>a+b;'}]});assert.equal(r.stdout.trim(),'42');
});
test('TypeScript uses the real compiler, including imports between files',async()=>{
 const r=await run({language:'typescript',code:'import { twice } from "./math";const n: number=21;console.log(twice(n));',filename:'main.ts',stdin:'',files:[{path:'math.ts',code:'export const twice=(n: number): number => n*2;'}],typescriptSource:fs.readFileSync(path.join(root,'vendor/typescript/typescript.js'),'utf8'),typescriptLibs:fs.readFileSync(path.join(root,'vendor/typescript/lib-data.json'),'utf8')},10000);assert.equal(r.exitCode,0,r.stderr);assert.equal(r.stdout.trim(),'42');
});
test('errors are visible while prior console output remains available',async()=>{
 const r=await run({language:'javascript',code:'console.log("before");throw new Error("visible failure");',stdin:'',filename:'main.js'});assert.equal(r.exitCode,1);assert.match(r.stdout,/before/);assert.match(r.stderr,/visible failure/);
});
test('TypeScript type errors appear before execution and valid typed code prints output',async()=>{
 const common={language:'typescript',stdin:'',filename:'main.ts',typescriptSource:fs.readFileSync(path.join(root,'vendor/typescript/typescript.js'),'utf8'),typescriptLibs:fs.readFileSync(path.join(root,'vendor/typescript/lib-data.json'),'utf8')};
 let r=await run({...common,code:'const n: number = "wrong";console.log(n);'},10000);assert.equal(r.exitCode,1);assert.match(r.stderr,/TS2322/);assert.equal(r.stdout,'');
 r=await run({...common,code:'const nums: number[] = [20,22];console.log(nums.reduce((a,b)=>a+b,0));'},10000);assert.equal(r.exitCode,0,r.stderr);assert.equal(r.stdout.trim(),'42');
});
test('non-terminating JavaScript is isolated and can be terminated',async()=>{
 await assert.rejects(run({language:'javascript',code:'while(true){}',stdin:'',filename:'main.js'},150),/timeout/);
});
test('MongoDB find and aggregation return calculated data, not syntax feedback',async()=>{
 const mingoSource=fs.readFileSync(path.join(root,'vendor/mingo/mingo.min.js'),'utf8');
 let r=await run({language:'mongodb',code:'db.employees.find({department:"Engineering"},{name:1,_id:0}).sort({name:-1});',stdin:'',mingoSource});assert.equal(r.exitCode,0,r.stderr);assert.deepEqual(JSON.parse(r.stdout),[{name:'Kabir'},{name:'Aarav'}]);
 r=await run({language:'mongodb',code:'db.scores.insertMany([{n:10},{n:20}]);db.scores.updateOne({n:10},{$inc:{n:5}});db.scores.aggregate([{$group:{_id:null,total:{$sum:"$n"}}}]);',stdin:'',mingoSource});assert.equal(r.exitCode,0,r.stderr);assert.equal(JSON.parse(r.stdout)[0].total,35);
});
test('SQL loads before reset and executes the complete script',async()=>{
 const {context,lab:l}=lab();const initSqlJs=require(path.join(root,'vendor/runtimes/sql/sql-wasm.js'));const SQL=await initSqlJs({locateFile:f=>path.join(root,'vendor/runtimes/sql',f)});
 const calls=[];context.SqlRun={async load(){calls.push('load');},resetDb(){calls.push('reset');this.db=new SQL.Database();},fmtTable:r=>JSON.stringify(r)};
 const r=await l.execute('sql',"CREATE TABLE t(v TEXT);INSERT INTO t VALUES('a;b');SELECT v FROM t;");assert.deepEqual(calls,['load','reset']);assert.equal(r.exitCode,0,r.stderr);assert.equal(JSON.parse(r.stdout)[0].values[0][0],'a;b');
 const bad=await l.execute('sql','SELECT * FROM missing;');assert.equal(bad.exitCode,1);assert.match(bad.stderr,/missing/);
});
test('missing native runtime does not send code to the network',async()=>{
 const {context,lab:l}=lab();context.navigator.onLine=true;
 context.LocalBridge={load:async()=>({languages:[]}),request:()=>assert.fail('Unexpected compiler request')};
 context.fetch=()=>assert.fail('Unexpected network request');
 await assert.rejects(l.execute('java','class Hello {}',''),/matching local runtime/);
});
test('native executions send source filenames and related files through the local bridge',async()=>{
 const {context,lab:l}=lab();let sent;
 context.SETTINGS={timeout:5};
 context.LocalBridge={load:async()=>({languages:['java']}),request:async(path,payload)=>{assert.equal(path,'run');sent=payload;return {status:'ok',stdout:'hello'};}};
 const files=[{path:'folder/Helper.java',code:'class Helper {}'}];
 const result=await l.execute('java','public class Hello {}','','folder/Hello.java',files);
 assert.equal(result.stdout,'hello');assert.equal(sent.filename,'folder/Hello.java');assert.equal(sent.files,files);
});
test('Python workspace imports another file using the actual Python interpreter',()=>{
 const {lab:l}=lab();const program=l.pythonProgram('from helper import value\nprint(value+2)','src/main.py',[{path:'src/helper.py',code:'value=40'}]);const {spawnSync}=require('node:child_process');const r=spawnSync('python',['-c',program],{encoding:'utf8'});assert.equal(r.status,0,r.stderr);assert.equal(r.stdout.trim(),'42');
});
